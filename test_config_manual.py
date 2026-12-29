from aegisloop.config import AppConfig

config = AppConfig.from_env()

print("AEGISLOOP CONFIGURATION")
print("-----------------------")
print("Environment:", config.environment.value)
print("Mode:", config.mode.value)
print("Log Level:", config.log_level)