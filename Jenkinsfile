pipeline {
    agent any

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
                echo 'Testing application dependencies'
                sh 'python3 -m py_compile app.py'
                sh 'test -f requirements.txt'
            }
        }
    }
}
