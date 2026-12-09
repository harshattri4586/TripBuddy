from tools.web_search import tavily_search
from tools.flight_tool import search_flights
from app import run_travel_agent

res = tavily_search("Best hotels in India")
# print(res)

flight_result = search_flights("Plan a 7 Japan trip from India")
# print(flight_result)

response = run_travel_agent(user_input="Plan a complete 7 days China trip from India including flights, hotels and sightseeing under 2 lakhs", thread_id="test_user")
print(f"FINAL RESPONSE:\n{response["answer"]}")