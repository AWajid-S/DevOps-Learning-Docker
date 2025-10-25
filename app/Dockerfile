# Step 1: Use a Python base image
FROM python:3.11-slim

# Step 2: Set the working directory
WORKDIR /app

# Step 3: Copy dependency file into the image
COPY requirements.txt .

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the application code
COPY . .

# Step 6: Define the command to run the Flask app
CMD ["python", "app.py"]

