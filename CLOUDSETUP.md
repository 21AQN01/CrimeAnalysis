# Project Cloud Setup

### Requirements:
- NRP/Nautilus account and access to Kubernetes cluster
- Access to NRP-hosted Gitlab account
- Docker and Kubernete config

### Project Cloud Setup

1. First clone the repo if not already using: git clone https://github.com/21AQN01/CrimeAnalysis.git

2. Go to directory using: cd CrimeAnalysis

3. Transfer the project from Github to Gitlab:
    1. Sign into NRP-hosted Gitlab
    2. Create a new project
    3. Open project and copy its SSH or HTTPS Git clone URL. 
    4. Open terminal and make sure to be in the project directory CrimeAnalysis.
    5. Add Gitlab repo as a remote using: git remote add gitlab [GitLab-repository-clone-URL]
    6. Make sure you're in the remote using git remote -v
    7. Push project files to Gitlab using: git push nautilus main

4. Build and push the Docker Image:
    1. Make sure .gitlab-ci.yml file has the pipeline
    2. Push latest project changes to Gitlab to trigger CI/CD pipeline
    3. On Gitlab, open Build > Pipelines section and make sure Docker image has been uploaded and have the Passed.
    4. Open Deploy > Container Registry section and verify that the Docker iamge has been uploaded.
    5. Docker image used: gitlab-registry.nrp-nautilus.io/anznm/crimeanalysis:latest

    