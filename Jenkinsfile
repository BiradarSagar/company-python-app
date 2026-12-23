pipeline{
    agent any
    environment{
        APP_NAME = "company-python-app"
        IMAGE_TAG = "v1"
    }
    stages{
        stage('Checkout'){
            steps{
                echo 'Application code checked out from GitHub'
            }
        }
        stage('Build'){
            steps{
                echo 'Insatlling python dependencies'
                sh 'python --version'
                sh 'python3 -m pip install -r requirements.txt'
            }
        }
        stage('Test'){
            steps{
                echo 'Running application tests'
                sh 'python3 -m pytest -v'
            }
        }
        stage('Build Build'){
            steps{
                sh '''
                docker rm -f company-app || true
                docker run -d --name company-app -p 5000:5000 ${APP_NAME}:${IMAGE_TAG}
                '''    
            }
        }
    }
    post{
        success{
            echo 'Application pipeline executed successfully'
        }
        failure{
            echo 'Pipeline failed. Check Console Output'
        }
        always{
            echo 'Pipeline execution finished'
        }
    }
}