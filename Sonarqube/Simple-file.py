trigger:
- main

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


# =====================================================
# INIT
# =====================================================

stages:

- stage: Init
  displayName: 'Terraform Init'

  jobs:
  - job: InitJob
    displayName: 'Terraform Init Job'

    steps:

    - checkout: self

    - task: AzureCLI@2
      displayName: 'Terraform Init'
      inputs:
        azureSubscription: '$(azureServiceConnection)'
        scriptType: 'bash'
        scriptLocation: 'inlineScript'
        workingDirectory: '$(Build.SourcesDirectory)/terraform'
        inlineScript: |
          echo "Checking Azure CLI..."
          az --version

          echo "Checking Terraform..."
          terraform version

          echo "Running Terraform Init..."

          terraform init -reconfigure \
            -backend-config="resource_group_name=$(backendResourceGroup)" \
            -backend-config="storage_account_name=$(backendStorageAccount)" \
            -backend-config="container_name=$(backendContainer)" \
            -backend-config="key=$(backendKey)" \
            -backend-config="use_azuread_auth=true"

          echo "Terraform Init completed."

    - task: PublishPipelineArtifact@1
      displayName: 'Publish Terraform Files'
      inputs:
        targetPath: '$(Build.SourcesDirectory)/terraform'
        artifact: 'terraform-files'


# =====================================================
# PLAN + SONARQUBE
# =====================================================

- stage: Plan
  displayName: 'Terraform Plan + SonarQube'
  dependsOn: Init

  jobs:
  - job: PlanJob
    displayName: 'Terraform Plan and SonarQube Analysis'

    steps:

    - checkout: self


    # =================================================
    # DOWNLOAD TERRAFORM FILES
    # =================================================

    - task: DownloadPipelineArtifact@2
      displayName: 'Download Terraform Files'
      inputs:
        artifact: 'terraform-files'
        path: '$(Pipeline.Workspace)/terraform'


    # =================================================
    # SONARQUBE PREPARE
    # =================================================

    - task: SonarQubePrepare@7
      displayName: 'Prepare SonarQube Analysis'
      inputs:
        SonarQube: 'SonarQube-VM2'
        scannerMode: 'cli'
        configMode: 'manual'
        cliProjectKey: 'headache-master'
        cliProjectName: 'Headache-Master'
        cliSources: '.'


    # =================================================
    # TERRAFORM PLAN
    # =================================================

    - task: AzureCLI@2
      displayName: 'Terraform Plan'
      inputs:
        azureSubscription: '$(azureServiceConnection)'
        scriptType: 'bash'
        scriptLocation: 'inlineScript'
        workingDirectory: '$(Pipeline.Workspace)/terraform'
        inlineScript: |
          echo "Running Terraform Init again..."

          terraform init -reconfigure \
            -backend-config="resource_group_name=$(backendResourceGroup)" \
            -backend-config="storage_account_name=$(backendStorageAccount)" \
            -backend-config="container_name=$(backendContainer)" \
            -backend-config="key=$(backendKey)" \
            -backend-config="use_azuread_auth=true"

          echo "Running Terraform Validate..."

          terraform validate

          echo "Running Terraform Plan..."

          terraform plan

          echo "Terraform Plan completed."


    # =================================================
    # SONARQUBE ANALYSIS
    # =================================================

    - task: SonarQubeAnalyze@7
      displayName: 'Run SonarQube Analysis'


    # =================================================
    # SONARQUBE QUALITY GATE
    # =================================================

    - task: SonarQubePublish@7
      displayName: 'Publish SonarQube Quality Gate'
      inputs:
        pollingTimeoutSec: '300'


# =====================================================
# APPLY
# =====================================================

- stage: Apply
  displayName: 'Terraform Apply'
  dependsOn: Plan

  jobs:
  - job: ApplyJob
    displayName: 'Terraform Apply Job'

    steps:

    - checkout: self

    - task: DownloadPipelineArtifact@2
      displayName: 'Download Terraform Files'
      inputs:
        artifact: 'terraform-files'
        path: '$(Pipeline.Workspace)/terraform'


    - task: AzureCLI@2
      displayName: 'Terraform Apply'
      inputs:
        azureSubscription: '$(azureServiceConnection)'
        scriptType: 'bash'
        scriptLocation: 'inlineScript'
        workingDirectory: '$(Pipeline.Workspace)/terraform'
        inlineScript: |
          echo "Running Terraform Init..."

          terraform init -reconfigure \
            -backend-config="resource_group_name=$(backendResourceGroup)" \
            -backend-config="storage_account_name=$(backendStorageAccount)" \
            -backend-config="container_name=$(backendContainer)" \
            -backend-config="key=$(backendKey)" \
            -backend-config="use_azuread_auth=true"

          echo "Running Terraform Apply..."

          terraform apply -auto-approve

          echo "Terraform Apply completed."