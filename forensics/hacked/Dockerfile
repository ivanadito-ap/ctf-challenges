FROM python:3.11-slim

# Add challenge user for isolation
RUN useradd -m ctf
WORKDIR /home/ctf

# Copy challenge script
COPY challenge.py .

# Run as non-root
USER ctf

# Expose port
EXPOSE 9082

CMD ["python3", "challenge.py"]