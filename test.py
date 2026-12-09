from tools.web_search import tavily_search
from tools.flight_tool import search_flights

res = tavily_search("Best hotels in India")
# print(res)

flight_result = search_flights("Plan a 7 Japan trip from India")
# print(flight_result)