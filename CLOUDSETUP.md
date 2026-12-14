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
    5. Docker image used under: gitlab-registry.nrp-nautilus.io/anznm/crimeanalysis:latest

5. Get to Nautilus Cluster
    1. Open terminal with kubectl
    2. Check access using: kubectl get nodes under namespace: gp-egine-mizzou-dsa-cloud

6. PerisistenVolumeClaim Access
    1. Check PVC status using: kubectl get pvc -n gp-engine-mizzou-dsa-cloud
    3. If not create PVC using: kubectl apply -f pvc.yaml -n [pvc-name] (<u>change to your pvc-name inside pvc.yaml as well!</u>) then verify using: kubectl get pvc -n [pvc-name].
    4. Update all the other YAML file's name in data-job.yaml, linear-job.yaml, randomf-job.yaml, and xg-job.yaml, using your pv-name under persistentVolumeClaim: claimName: [pvc-name]

7. Run Kubernetes Jobs and Review Outputs
    1. Run data preparation file first using: kubectl apply -f data-job.yaml -n gp-engine-mizzou-dsa-cloud
    2. Run linear regression model second using: kubectl apply -f linear-job.yaml -n gp-engine-mizzou-dsa-cloud
    3. Run random forest model third using: kubectl apply -f randomf-job.yaml -n gp-engine-mizzou-dsa-cloud
    4. Run XGBoost model fourth using: kubectl apply -f xg-job.yaml -n gp-engine-mizzou-dsa-cloud.
    5. Monitor the jobs using: kubectl get jobs -n gp-engine-mizzou-dsa-cloud
    6. Monitor the pods using: kubectl get pods -n gp-engine-mizzou-dsa-cloud
    7. To review outputs use: kubectl logs [pod-name] -n gp-engine-mizzou-dsa-cloud.




    