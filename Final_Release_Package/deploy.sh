#!/bin/bash

# ROS2 Robotics Lab - Edge Deployment Script
# This script automates the setup and deployment of the system using Docker Compose.

echo "------------------------------------------------"
echo "Starting ROS2 Robotics Lab Deployment..."
echo "------------------------------------------------"

# Check if Docker is installed
if ! [ -x "$(command -v docker)" ]; then
  echo 'Error: docker is not installed.' >&2
  exit 1
fi

# Check if Docker Compose is installed
if ! [ -x "$(command -v docker-compose)" ]; then
  echo 'Error: docker-compose is not installed.' >&2
  exit 1
fi

# Build and start the containers
echo "Building and starting containers in detached mode..."
docker-compose up --build -d

if [ $? -eq 0 ]; then
  echo "------------------------------------------------"
  echo "Deployment Successful!"
  echo "Use 'docker-compose logs -f' to see real-time logs."
  echo "Use 'docker-compose ps' to see running services."
  echo "------------------------------------------------"
else
  echo "Deployment failed. Please check the error messages above."
  exit 1
fi
