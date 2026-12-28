import httpx2
from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider
from pydantic_ai_harness import CodeMode

from constants import LOCAL_TO_ID, LocalNames
from models import DailyForecast, Forecasts, ModelForecast

model = OllamaModel("lfm3", provider=OllamaProvider(base_url="http://localhost:11434/v1"))
agent = Agent(model, capabilities=[CodeMode()])


@agent.tool_plain
async def get_weather_forecast(local: LocalNames) -> list[ModelForecast]:
    """Get the daily 10-day weather forecast from today for a specific location (such as a city or town) in Portugal."""

    local_id = LOCAL_TO_ID[local]

    async with httpx2.AsyncClient() as client:
        url = f"https://api.ipma.pt/public-data/forecast/aggregate/{local_id}.json"

        response = await client.get(url)
        response.raise_for_status()
        raw_data = Forecasts.validate_json(response.content)

    return [
        ModelForecast(
            min_temperature=forecast.t_min,
            max_temperature=forecast.t_max,
            date=forecast.data_prev.date(),
        )
        for forecast in raw_data
        if isinstance(forecast, DailyForecast)
    ]

app = agent.to_web()

if __name__ == "__main__":
    result = agent.run_sync(
        "Over the next 3 days, which is warmer on average, Lisboa or Porto? Give the average max temperature for each."
    )

    print(result.output)

    for m in result.all_messages():
        print(m)
