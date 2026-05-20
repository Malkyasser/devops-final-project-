pipeline {
    agent any

    environment {
        IMAGE_NAME = "attendance-system"
        CONTAINER_NAME = "attendance-app"
        APP_PORT = "5000"
    }

    stages {

        stage('Checkout') {
            steps {
                echo '📥 Pulling code from GitHub...'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo '📦 Installing Python dependencies...'
                sh '''
                    pip install -r requirements.txt --quiet
                    pip install pytest --quiet
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo '🧪 Running Python tests...'
                sh 'pytest tests/ -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo '🐳 Building Docker image...'
                sh "docker build -t ${IMAGE_NAME} ."
            }
        }

        stage('Deploy') {
            steps {
                echo '🚀 Deploying container...'
                sh '''
                    # Stop and remove old container if running
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true

                    # Run new container
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        -p ${APP_PORT}:5000 \
                        ${IMAGE_NAME}
                '''
            }
        }

    }

    post {
        success {
            echo '✅ Pipeline finished successfully! App is running on port 5000.'
        }
        failure {
            echo '❌ Pipeline failed. Check the logs above.'
        }
        always {
            echo '🧹 Pipeline complete.'
        }
    }
}
