# 1. Base Image: Start with a lightweight version of Python 3.9
# "slim" means it has just the essentials, keeping our app small.
FROM python:3.9-slim

# 2. Work Directory: Set the folder inside the container where we will work
# Think of this like "cd /app"
WORKDIR /app

# 3. Dependencies: Copy just the requirements file first
# We do this separately to use Docker's "cache". If requirements don't change,
# Docker skips installing them again next time!
COPY requirements.txt .

# 4. Install: Run the command to install our libraries
# --no-cache-dir keeps the image small by removing temporary download files
RUN pip install --no-cache-dir -r requirements.txt

# 5. Application Code: Copy the rest of your project into the container
COPY . .

# 6. Port: Tell Docker this container will listen on port 8501 (for Streamlit)
EXPOSE 8501

# 7. Command: The command to run when the container starts
CMD ["streamlit", "run", "dashboard.py", "--server.port=8501", "--server.address=0.0.0.0", "--browser.serverAddress=localhost"]
