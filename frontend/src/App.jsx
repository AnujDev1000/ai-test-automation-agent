
import { useState } from "react";
import {
  BrowserRouter,
  Routes,
  Route,
  useNavigate,
  useParams,
  Link,
} from "react-router-dom";

const API_URL = "http://127.0.0.1:8000/api/run-tests";
const BACKEND_URL = "http://127.0.0.1:8000";

function getScreenshotUrl(path) {
  if (!path) return null;

  const filename = path.split(/[\\/]/).pop();
  return `${BACKEND_URL}/screenshots/${encodeURIComponent(filename)}`;
}

function Header() {
  return (
    <header className="border-b border-slate-200 bg-white">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">
        <Link to="/" className="text-lg font-semibold tracking-tight text-slate-900">
          TestPilot
          <p className="mt-1 text-xs font-normal text-slate-500">
            AI-powered test automation
          </p>
        </Link>
        <span className="flex items-center gap-2 text-xs text-slate-500">
          <span className="h-2 w-2 rounded-full bg-green-500" />
          Backend connected
        </span>
      </div>
    </header>
  );
}

function Status({ status }) {
  const passed = status === "passed";

  return (
    <span className={`rounded-full px-2.5 py-1 text-xs font-medium ${
      passed
        ? "bg-green-50 text-green-700"
        : "bg-red-50 text-red-700"
    }`}>
      {status}
    </span>
  );
}

function Dashboard({ report, setReport }) {
  const navigate = useNavigate();

  const [url, setUrl] = useState("https://www.saucedemo.com/");
  const [requirements, setRequirements] = useState(
    "Verify that the login page is displayed.\nVerify login with valid credentials.\nVerify that products are displayed after login.\nVerify that a product can be added to the cart."
  );

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const tests = report?.test_results || [];

  async function runTests() {
    const requirementList = requirements
      .split("\n")
      .map((item) => item.trim())
      .filter(Boolean);

    if (!url.trim() || !requirementList.length) {
      setError("Enter an application URL and at least one requirement.");
      return;
    }

    setLoading(true);
    setError("");
    setReport(null);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          url: url.trim(),
          requirements: requirementList,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Test execution failed.");
      }

      setReport(data);
    } catch (err) {
      setError(err.message || "Unable to connect to backend.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="mx-auto max-w-6xl px-6 py-10">
      <div className="mb-8">
        <h1 className="text-2xl font-semibold tracking-tight text-slate-900">
          Test executions
        </h1>
        <p className="mt-2 text-sm text-slate-500">
          Run tests and review individual execution reports.
        </p>
      </div>

      {/* Test configuration */}
      <section className="mb-8 rounded-xl border border-slate-200 bg-white p-6">
        <h2 className="text-sm font-semibold text-slate-900">
          New test execution
        </h2>

        <label className="mb-2 mt-5 block text-sm font-medium text-slate-700">
          Application URL
        </label>
        <input
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          className="w-full rounded-lg border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
        />

        <label className="mb-2 mt-5 block text-sm font-medium text-slate-700">
          Testing requirements
        </label>
        <textarea
          rows={5}
          value={requirements}
          onChange={(e) => setRequirements(e.target.value)}
          className="w-full resize-y rounded-lg border border-slate-200 px-3 py-3 text-sm leading-6 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
        />

        <button
          onClick={runTests}
          disabled={loading}
          className="mt-5 rounded-lg bg-slate-900 px-5 py-3 text-sm font-medium text-white transition hover:bg-slate-700 disabled:opacity-50"
        >
          {loading ? "Executing tests..." : "Run tests →"}
        </button>

        {error && (
          <p className="mt-3 text-sm text-red-600">{error}</p>
        )}
      </section>

      {/* Execution summary */}
      {report && (
        <>
          <section className="mb-8 grid grid-cols-3 gap-4">
            {[
              ["Total tests", report.total_tests],
              ["Passed", report.passed],
              ["Failed", report.failed],
            ].map(([label, value]) => (
              <div key={label} className="rounded-xl border border-slate-200 bg-white p-5">
                <p className="text-xs text-slate-500">{label}</p>
                <p className="mt-2 text-2xl font-semibold text-slate-900">
                  {value}
                </p>
              </div>
            ))}
          </section>

          {/* Test list */}
          <section className="overflow-hidden rounded-xl border border-slate-200 bg-white">
            <div className="border-b border-slate-200 px-6 py-4">
              <h2 className="text-sm font-semibold text-slate-900">
                Executed tests
              </h2>
              <p className="mt-1 text-xs text-slate-500">
                Select a test to view its execution details.
              </p>
            </div>

            {tests.map((test, index) => (
              <button
                key={`${test.test_name}-${index}`}
                onClick={() => navigate(`/tests/${index}`)}
                className="flex w-full items-center justify-between gap-4 border-b border-slate-100 px-6 py-5 text-left last:border-0 hover:bg-slate-50"
              >
                <div className="min-w-0">
                  <p className="truncate text-sm font-medium text-slate-800">
                    {test.test_name}
                  </p>
                  <p className="mt-1 text-xs text-slate-400">
                    Priority: {test.priority}
                  </p>
                </div>
                <div className="flex shrink-0 items-center gap-3">
                  <Status status={test.status} />
                  <span className="text-slate-400">→</span>
                </div>
              </button>
            ))}
          </section>
        </>
      )}

      {!report && !loading && (
        <div className="rounded-xl border border-dashed border-slate-300 bg-white py-12 text-center">
          <p className="text-sm text-slate-500">
            No test executions yet.
          </p>
          <p className="mt-1 text-xs text-slate-400">
            Run your first test to see the results here.
          </p>
        </div>
      )}
    </main>
  );
}

function TestDetails({ report }) {
  const { testId } = useParams();
  const navigate = useNavigate();

  const test = report?.test_results?.[Number(testId)];

  if (!test) {
    return (
      <main className="mx-auto max-w-5xl px-6 py-10">
        <button onClick={() => navigate("/")} className="text-sm text-blue-600">
          ← Back to executions
        </button>
        <p className="mt-8 text-sm text-slate-500">
          Test details are unavailable. Run the tests again from the dashboard.
        </p>
      </main>
    );
  }

  const failedSteps = test.steps?.filter((step) => step.status === "failed") || [];

  const screenshots = failedSteps
    .map((step) => step.screenshot)
    .filter(Boolean);

  return (
    <main className="mx-auto max-w-5xl px-6 py-10">
      <button
        onClick={() => navigate("/")}
        className="mb-8 text-sm text-slate-500 hover:text-slate-900"
      >
        ← Back to executions
      </button>

      {/* Test information */}
      <section className="rounded-xl border border-slate-200 bg-white p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <p className="text-xs text-slate-400">TEST DETAILS</p>
            <h1 className="mt-2 text-xl font-semibold text-slate-900">
              {test.test_name}
            </h1>
            <p className="mt-2 text-sm text-slate-500">
              Priority: {test.priority}
            </p>
          </div>
          <Status status={test.status} />
        </div>
      </section>

      {/* Execution steps */}
      <section className="mt-6 rounded-xl border border-slate-200 bg-white p-6">
        <h2 className="text-sm font-semibold text-slate-900">
          Execution steps
        </h2>

        <div className="mt-5 divide-y divide-slate-100">
          {(test.steps || []).map((step, index) => (
            <div key={index} className="py-4 first:pt-0 last:pb-0">
              <div className="flex items-start justify-between gap-3">
                <div>
                  <p className="text-sm font-medium text-slate-800">
                    {index + 1}. {step.step}
                  </p>
                  {step.error && (
                    <p className="mt-2 whitespace-pre-wrap break-words text-xs leading-5 text-red-600">
                      {step.error}
                    </p>
                  )}
                </div>
                <Status status={step.status} />
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Screenshots */}
      <section className="mt-6 rounded-xl border border-slate-200 bg-white p-6">
        <h2 className="text-sm font-semibold text-slate-900">
          Failure screenshots
        </h2>

        {screenshots.length > 0 ? (
          <div className="mt-5 space-y-5">
            {screenshots.map((path, index) => (
              <div key={`${path}-${index}`}>
                <p className="mb-2 text-xs text-slate-500">
                  Failure screenshot {index + 1}
                </p>
                <a
                  href={getScreenshotUrl(path)}
                  target="_blank"
                  rel="noreferrer"
                >
                  <img
                    src={getScreenshotUrl(path)}
                    alt={`Failure screenshot ${index + 1}`}
                    className="w-full rounded-lg border border-slate-200"
                  />
                </a>
              </div>
            ))}
          </div>
        ) : (
          <p className="mt-4 text-sm text-slate-400">
            No failure screenshot was recorded for this test.
          </p>
        )}
      </section>

      {/* AI analysis */}
      {test.status === "failed" && (
        <section className="mt-6 rounded-xl border border-slate-200 bg-white p-6">
          <h2 className="text-sm font-semibold text-slate-900">
            AI failure analysis
          </h2>
          <div className="mt-4 whitespace-pre-wrap text-sm leading-7 text-slate-600">
            {test.failure_analysis ? (
              <div className="mt-4 space-y-4">
                <div>
                  <p className="text-xs font-semibold text-slate-500">FAILED STEP</p>
                  <p className="mt-1 text-sm text-slate-700">
                    {test.failure_analysis.failed_step}
                  </p>
                </div>

                <div>
                  <p className="text-xs font-semibold text-slate-500">ROOT CAUSE</p>
                  <p className="mt-1 text-sm text-slate-700">
                    {test.failure_analysis.root_cause}
                  </p>
                </div>

                <div>
                  <p className="text-xs font-semibold text-slate-500">SUGGESTED FIX</p>
                  <p className="mt-1 text-sm text-slate-700">
                    {test.failure_analysis.suggested_fix}
                  </p>
                </div>
              </div>
            ) : (
              <p className="mt-4 text-sm text-slate-400">
                No failure analysis available.
              </p>
            )}
          </div>
          <p className="mt-4 text-xs text-slate-400">
            Analysis is currently generated for the complete test run.
          </p>
        </section>
      )}
    </main>
  );
}

function AppContent() {
  const [report, setReport] = useState(null);

  return (
    <>
      <Header />
      <Routes>
        <Route
          path="/"
          element={<Dashboard report={report} setReport={setReport} />}
        />
        <Route
          path="/tests/:testId"
          element={<TestDetails report={report} />}
        />
      </Routes>
    </>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AppContent />
    </BrowserRouter>
  );
}
