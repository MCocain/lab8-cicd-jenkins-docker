pipeline {
    agent any

    environment {
        IMAGE_NAME = "lab8-flask-app"
        CONTAINER_NAME = "lab8-flask-container"
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub...'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t $IMAGE_NAME:$BUILD_NUMBER .'
                sh 'docker tag $IMAGE_NAME:$BUILD_NUMBER $IMAGE_NAME:latest'
            }
        }

        stage('Stop Old Container') {
            steps {
                echo 'Stopping old container if exists...'
                sh 'docker rm -f $CONTAINER_NAME || true'
            }
        }

        stage('Deploy Container') {
            steps {
                echo 'Deploying new container...'
                sh 'docker run -d --name $CONTAINER_NAME -p 5000:5000 $IMAGE_NAME:latest'
            }
        }

        stage('Test Application') {
            steps {
                echo 'Testing Flask application...'
                sh 'sleep 5'
                sh 'curl -f http://localhost:5000'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed!'
        }
    }
}
