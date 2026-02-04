# Use a base image with Python
FROM python:3.10

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Set the working directory
WORKDIR /workspace

# Copy the requirements files
COPY requirements.txt requirements-dev.txt /workspace/

# Install dependencies
RUN pip install --upgrade pip \
    && pip install -r requirements.txt \
    && pip install -r requirements-dev.txt

# Copy the rest of the application code
COPY . /workspace/

# Default command to run pytest
CMD ["pytest", "--maxfail=1", "--disable-warnings", "-q"]
