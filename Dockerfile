
# 1. Start with a lightweight Python image
FROM python:3.13-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy dependency list into the container
COPY requirements.txt .

# 4. Install project dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the project files into the container
COPY . .

# 6. Document the port used by Streamlit
EXPOSE 8501

# 7. Start the Streamlit dashboard
CMD ["streamlit", "run", "app/dashboard.py", "--server.address=0.0.0.0", "--server.port=8501"]
