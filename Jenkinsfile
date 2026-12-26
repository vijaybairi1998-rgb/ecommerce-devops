pipeline {
    agent any

    environment {
        AWS_REGION = 'ap-south-1'
        ECR_REPOSITORY = '149706474669.dkr.ecr.ap-south-1.amazonaws.com/ecommerce-app'
        IMAGE_TAG = 'v2'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out E-Commerce project from GitHub'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Python Flask application'
                sh 'python3 --version'
                sh 'python3 -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Testing application'
                sh 'python3 -m py_compile app.py'
                sh 'test -f requirements.txt'
            }
        }

        stage('Application Test') {
            steps {
                sh '''
                    python3 - <<'PY'
from app import app
client = app.test_client()
assert client.get("/").status_code == 200
assert client.get("/health").json["status"] == "healthy"
print("Application tests passed")
PY
                '''
            }
        }
        stage('SonarQube Analysis') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'

                    withSonarQubeEnv('sonarqube-cloud') {
                        sh "${scannerHome}/bin/sonar-scanner"
                          
                    }
                }
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t ecommerce-app:v2 .'
            }
        }

        stage('ECR Push') {
            steps {
                sh '''
                    aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin 149706474669.dkr.ecr.ap-south-1.amazonaws.com
                    docker tag ecommerce-app:v2 $ECR_REPOSITORY:$IMAGE_TAG
                    docker push $ECR_REPOSITORY:$IMAGE_TAG
                '''
            }
        }
    }
 }
