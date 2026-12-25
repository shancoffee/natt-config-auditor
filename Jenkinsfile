pipeline {
    agent any

    triggers {
        pollSCM('H/5 * * * *')
    }

    environment {
        WEBEX_TOKEN   = credentials('webex-token')
        WEBEX_ROOM_ID = credentials('webex-room')
    }

    stages {
        stage('Install') {
            steps {
                sh 'python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt'
            }
        }
        stage('Lint') {
            steps {
                sh '.venv/bin/flake8 --exclude=.venv,.git,__pycache__,.pytest_cache'
            }
        }
        stage('Test') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }
        stage('Audit') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'device-creds',
                        usernameVariable: 'DEVICE_USER', passwordVariable: 'DEVICE_PASS')]) {
                    catchError(buildResult: 'UNSTABLE', stageResult: 'UNSTABLE') {
                        sh 'DEVICE_HOST=10.10.20.181 .venv/bin/python auditor.py'
                    }
                }
            }
        }
    }

    post {
        always {
            sh ".venv/bin/python ci_notify.py ${currentBuild.currentResult} || true"
        }
    }
}
