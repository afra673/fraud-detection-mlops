pipeline {
    agent any
    triggers { pollSCM('H/2 * * * *') }
    stages {
        stage('Build') {
            steps { bat 'docker build -t fraud-api:%BUILD_NUMBER% .' }
        }
        stage('Test') {
            steps { bat '''docker run --rm fraud-api:%BUILD_NUMBER% python -c "import app; assert app.health()['status'] == 'ok'"''' }
        }
        stage('Deploy') {
            steps {
                bat 'minikube image load fraud-api:%BUILD_NUMBER%'
                bat 'kubectl set image deployment/fraud-api api=fraud-api:%BUILD_NUMBER%'
                bat 'kubectl rollout status deployment/fraud-api --timeout=300s'
            }
        }
    }
}