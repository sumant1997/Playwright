
pipeline {
    agent { label 'desktop-agent' }

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout Code') {
            steps {
                deleteDir()
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m venv .venv'
                bat 'C:\\Python315\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Install Playwright Browsers') {
            steps {
                bat 'C:\\Python315\\python.exe -m playwright install chromium'
            }
        }

        stage('Execute Test Cases') {
            steps {
                bat 'C:\\Python315\\python.exe -m pytest -v --headed --base-url=https://practicetestautomation.com/practice-test-login --junitxml=reports/results.xml --html=reports/report.html --self-contained-html --screenshot=only-on-failure --tracing=retain-on-failure'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**,test-results/**',
                             allowEmptyArchive: true

            script {
                if (fileExists('reports/results.xml')) {
                    junit 'reports/results.xml'
                }
            }
        }

        success {
            echo 'Automation execution successful'
        }

        failure {
            echo 'Automation execution failed'
        }
    }
}
