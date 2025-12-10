FROM python:3.11-alpine

# Install system tools
RUN apk add --no-cache \
    curl \
    net-tools \
    iproute2

# Install Python packages
RUN pip install --no-cache-dir \
    flask \
    psycopg2-binary

# Create app directory
WORKDIR /app

# Copy Python file
COPY app.py .

# Expose port
EXPOSE 5000

# Run the app
CMD ["python", "app.py"]