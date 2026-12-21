// jenkins pipeline for calculator project
pipeline {
    agent any

    stages {
        stage('Clone/Pull Repository') {
            steps {
                // get latest code from git repo
                git branch: 'main', url: 'https://github.com/nouransherif0/cloudtask4.git'
            }
        }

        stage('Build project') {
            steps {
                // check syntax by compiling python files
                sh 'python3 -m py_compile calc.py testcalc.py'
            }
        }

        stage('Run Unit Tests') {
            steps {
                // run all unit tests
                sh 'python3 -m unittest testcalc.py -v'
            }
        }
    }
}
