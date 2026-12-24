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

        stage('Build') {
    steps {
        echo 'Preparing Python dependencies for Docker'

        sh '''
            python3 -m venv .venv

            .venv/bin/pip install -r requirements.txt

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