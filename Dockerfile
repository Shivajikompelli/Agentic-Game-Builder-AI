
#  Agentic Game-Builder AI 


FROM python:3.12-slim

LABEL maintainer="game-builder-agent"
LABEL description="Agentic AI that generates browser games from natural language (powered by Groq)"

# Create a non-root user for security
RUN useradd -m -s /bin/bash gamebuilder

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY agents/ ./agents/
COPY utils/ ./utils/
COPY main.py .

# Create output directory and set permissions
RUN mkdir -p /output && chown -R gamebuilder:gamebuilder /app /output

USER gamebuilder

# The OUTPUT_DIR env var tells the agent where to write generated files
ENV OUTPUT_DIR=/output

# Run interactively — user types their game idea and answers questions
ENTRYPOINT ["python", "main.py"]
