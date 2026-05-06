pipeline {
    agent any

    environment {
        DOCKER_USER   = "zharfanfw"
        DOCKER_HUB_ID = "dockerhub-login"
        GIT_REPO_URL  = "https://github.com/zharfanfw/tp2-cloud.git"
    }

    stages {
        stage('Checkout Code') {
            steps {
                git branch: 'main', url: "${GIT_REPO_URL}"
            }
        }

        stage('Build & Push Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: "${DOCKER_HUB_ID}",
                    passwordVariable: 'PASS',
                    usernameVariable: 'USER'
                )]) {
                    sh "docker build -t ${DOCKER_USER}/konsol-backend:latest ./backend"
                    sh "docker build -t ${DOCKER_USER}/konsol-frontend:latest ./frontend"
                    sh "echo ${PASS} | docker login -u ${USER} --password-stdin"
                    sh "docker push ${DOCKER_USER}/konsol-backend:latest"
                    sh "docker push ${DOCKER_USER}/konsol-frontend:latest"
                }
            }
        }

        stage('Deploy ke AKS') {
            steps {
                withKubeConfig([credentialsId: 'aks-config']) {
                    sh "kubectl apply -f konsol-k8s.yaml"
                    sh "kubectl apply -f konsol-ingress.yaml"
                    sh "kubectl rollout restart deployment backend-konsol"
                    sh "kubectl rollout restart deployment frontend-konsol"
                }
            }
        }
    }
}
