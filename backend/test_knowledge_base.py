
from app.agents.knowledge_base import (
    store_failure,
    search_similar_failures
)

store_failure(
    test_name="Verify YouTube Search",
    failed_step="Click search button",
    root_cause="The locator did not uniquely identify the search button.",
    suggested_fix="Use a specific accessible role and name."
)

results = search_similar_failures(
    "Search button click is timing out",
    limit=3
)

print("Similar failures:")
for item in results:
    print(item)
