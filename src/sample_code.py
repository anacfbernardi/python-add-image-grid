import os
import asyncio

def print_message(message: str) -> None:
    print(message)

def print_message_from_env() -> None:
    env_config_message = os.getenv("ENV_CONFIG_MESSAGE")
    print(env_config_message)


async def async_print_message(message: str) -> None:
    await asyncio.sleep(100)
    print(message)