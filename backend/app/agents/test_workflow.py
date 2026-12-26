
from typing import TypedDict, Any
from langgraph.graph import StateGraph, START, END

from app.agents.test_generator import generate_test_plan
from app.agents.browser_executer import execute_test_steps
from app.agents.failure_analyzer import analyze_failure
from app.agents.url_security import validate_target_url


# Shared data between workflow nodes
class TestState(TypedDict, total=False):
    url: str
    requirements: list[str]
    test_plan: Any
    execution_results: list
    final_report: dict


# Node 1: Generate test cases
def generate_node(state: TestState):
    print("Generating test cases...")

    plan = generate_test_plan(
        url=state["url"],
        requirements=state["requirements"]
    )

    return {"test_plan": plan}


# Node 2: Execute generated test cases
def execute_node(state: TestState):
    print("Executing test cases...")

    plan = state["test_plan"]
    all_results = []

    for test_case in plan.test_cases:
        result = execute_test_steps(
            url=plan.application_url,
            steps=test_case.steps
        )

        all_results.append({
            "test_name": test_case.test_name,
            "priority": test_case.priority,
            "status": result["status"],
            "steps": result["results"]
        })

    return {"execution_results": all_results}


# Node 3: Analyze execution results
def analyze_node(state: TestState):
    execution_results = state["execution_results"]

    total_tests = len(execution_results)
    passed_tests = sum(
        1 for test in execution_results
        if test["status"] == "passed"
    )
    failed_tests = total_tests - passed_tests

    expected_ids = {
        f"REQ-{index}"
        for index in range(1, len(state["requirements"]) + 1)
    }

    covered_ids = {
        test.requirement_id
        for test in state["test_plan"].test_cases
    }

    missing_requirements = sorted(expected_ids - covered_ids)

    coverage_report = {
        "total_requirements": len(expected_ids),
        "covered_requirements": len(expected_ids & covered_ids),
        "missing_requirements": missing_requirements,
        "coverage_status": (
            "complete" if not missing_requirements else "incomplete"
        )
    }

    failed_tests = [
        test for test in execution_results
        if test["status"] == "failed"
    ]

    failure_analysis = analyze_failure(failed_tests)

    # Attach individual analysis to corresponding test
    analysis_map = {
        item["test_name"]: item
        for item in failure_analysis
    }      

    for test in failed_tests:
        test["failure_analysis"] = analysis_map.get(
            test["test_name"],
            {}
        )
    failed_tests_count = len(failed_tests)
    final_report = {
        "total_tests": total_tests,
        "passed": passed_tests,
        "failed":  failed_tests_count,
        "overall_status": (
            "failed" if failed_tests else "passed"
        ),
        "requirement_coverage": coverage_report,
        "test_results": execution_results,
        "failure_analysis": failure_analysis
    }

    return {"final_report": final_report}


# Build LangGraph workflow
workflow = StateGraph(TestState)

workflow.add_node("generate", generate_node)
workflow.add_node("execute", execute_node)
workflow.add_node("analyze", analyze_node)

workflow.add_edge(START, "generate")
workflow.add_edge("generate", "execute")
workflow.add_edge("execute", "analyze")
workflow.add_edge("analyze", END)

test_graph = workflow.compile()


def run_test_workflow(url: str, requirements: list[str]):
     # Step 1: Validate URL before invoking LangGraph
    validate_target_url(url)

    result = test_graph.invoke({
        "url": url,
        "requirements": requirements
    })
    print("LangGraph returned keys:", result.keys())
    return result["final_report"]
