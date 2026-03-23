def get_openrouter_api_key():
    api_key = os.getenv("OPENROUTER_API_KEY")

    if api_key:
        return api_key

    env_vars = dotenv_values(".env")
    api_key = env_vars.get("OPENROUTER_API_KEY")

    if not api_key:
        raise HTTPException(status_code=500, detail="OPENROUTER_API_KEY не найден ни в переменных окружения, ни в .env")

    return api_key