def hello():
    message = "Hello SonarQube"
    print(message)


hello()
pool:
  name: 'Multi_agent'
  demands:
    - Agent.Name -equals Agent2

variables:
  azureServiceConnection: 'terraform-azure'

  backendResourceGroup: 'RG1'
  backendStorageAccount: 'testpractice1'
  backendContainer: 'testpractice'
  backendKey: 'terraform.tfstate'

  sonarServiceConnection: 'SonarQube-VM2'
  sonarProjectKey: 'test-sonarqube'
  sonarProjectName: 'Test SonarQube Connection'