# Configuration file for webhook settings
# Update the N8N_HOST to your N8N device's IP address

# N8N Configuration
N8N_HOST = "localhost"  # N8N running locally on Mac
N8N_PORT = 5678
N8N_WEBHOOK_PATH = "webhook-test/chicago"

# Construct the full webhook URL
N8N_WEBHOOK_URL = f"http://{N8N_HOST}:{N8N_PORT}/{N8N_WEBHOOK_PATH}"

# Example configurations for different setups:
# For local N8N: N8N_HOST = "localhost"
# For N8N on another device: N8N_HOST = "192.168.1.100" (replace with actual IP)
# For N8N in Docker: N8N_HOST = "host.docker.internal" (if running in Docker)
# For cloud N8N: N8N_HOST = "your-n8n-domain.com"

print(f"N8N Webhook URL configured as: {N8N_WEBHOOK_URL}")