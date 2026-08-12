def hello():
    message = "Hello SonarQube"
    print(message)


hello()
pool:
  name: 'Multi_agent'
  demands:
    - Agent.Name -equals Agent2