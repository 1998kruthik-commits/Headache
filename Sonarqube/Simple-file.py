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

  stages:

# =====================================================
# INIT STAGE
# =====================================================

- stage: Init
  displayName: 'Terraform Init'

  jobs:
  - job: InitJob
    displayName: 'Init Job'

    steps:

    - checkout: self

    # SONARQUBE
    - task: SonarQubePrepare@7
      displayName: 'Prepare SonarQube Analysis'
      inputs:
        SonarQube: '$(sonarServiceConnection)'
        scannerMode: 'cli'
        configMode: 'manual'
        cliProjectKey: '$(sonarProjectKey)'
        cliProjectName: '$(sonarProjectName)'
        cliSources: '.'
        extraProperties: |
          sonar.branch.name=Dev

    - task: SonarQubeAnalyze@7
      displayName: 'Run SonarQube Analysis'

    - task: SonarQubePublish@7
      displayName: 'Publish SonarQube Results'
      inputs:
        pollingTimeoutSec: '300'

    # TERRAFORM INIT
    - task: AzureCLI@2
      displayName: 'Terraform Init'
      inputs:
        azureSubscription: '$(azureServiceConnection)'
        scriptType: 'bash'
        scriptLocation: 'inlineScript'
        workingDirectory: '$(Build.SourcesDirectory)/terraform'
        inlineScript: |
          echo "Checking Azure CLI..."