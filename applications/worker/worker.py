from time import sleep
import boto3

def process_job(message):
    print("Processing job:", message)
    sleep(1)

def main():
    print("Worker started...")
    # Placeholder for SQS polling
    while True:
        print("Waiting for messages...")
        sleep(10)

if __name__ == "__main__":
    main()
