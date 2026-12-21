pipeline {
    agent any
    stages {
        stage('Clone/Pull Repository') {
            steps {
                git branch: 'main', url: 'https://github.com/nouransherif0/cloudtask4.git'
            }
        }

        stage('Build project') {
            steps {
                sh 'python3 -m py_compile calc.py testcalc.py'
            }
        }

        stage('Run Unit Tests') {
            steps {
                sh 'python3 -m unittest testcalc.py -v'
            }
        }
    }
}
