cd "$(dirname "$0")/../.."
MODELS='{"A":"claude-sonnet-5-5","B":"claude-haiku-5-5","C":"claude-sonnet-4-6","D":"claude-haiku-5-5"}' SECRETS='{"B":"You are bored."}' node workshop/run.mjs 30 200
