
pipeline {

    agent any

    environment {
        APP_NAME = 'company-python-app'
        IMAGE_TAG = 'v1'
    }

    stages {

        stage('Build') {
            steps {
                echo 'Installing Python dependencies'

                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running application tests'

                sh '.venv/bin/pytest -v'
            }
        }

        stage('Prepare Docker Dependencies') {
            steps {
                echo 'Downloading packages for offline Docker build'

                sh '''
                    mkdir -p wheelhouse

                    .venv/bin/pip download \
                        --only-binary=:all: \
                        --dest wheelhouse \
                        -r requirements.txt

                    echo "Downloaded packages:"
                    ls -lh wheelhouse
                '''
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image'

                sh 'docker build -t ${APP_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying application'

                sh '''
                    docker rm -f company-app || true
                    docker run -d --name company-app -p 5000:5000 ${APP_NAME}:${IMAGE_TAG}
                '''
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}
