pipeline {
    agent any
    environment {
        IMAGE = "cicd-practice:${env.BUILD_NUMBER}"
    }
    stages {
        stage('Install') {
            steps {
                sh 'python3 -m venv venv && . venv/bin/activate && pip install -r requirements-dev.txt'
            }
        }
        stage('Lint & Test') {
            steps {
                sh '. venv/bin/activate && flake8 app.py test_app.py --max-line-length=100 && pytest --cov=app'
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t $IMAGE .'
            }
        }
        stage('Smoke Test') {
            steps {
                sh '''
                  docker run -d --name smoke -p 5000:5000 $IMAGE
                  sleep 5
                  curl -f http://localhost:5000/health
                '''
            }
            post {
                always { sh 'docker rm -f smoke || true' }
            }
        }
    }
}
