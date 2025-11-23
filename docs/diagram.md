# Mermaid chart

```mermaid
flowchart TB

subgraph Developer["👨‍💻 Developer"]
    Git[Git Push to CodeCommit/GitHub]
end

subgraph CICD["🚀 CI/CD Pipeline (AWS Native)"]
    CP[CodePipeline]
    CB1[CodeBuild - Lint/Test/Unit Tests]
    CB2[CodeBuild - SAST/Secret Scan\nCodeQL + Gitleaks + Trivy]
    CB3[CodeBuild - Build & Push Docker Image\nto ECR]
    CD[CodeDeploy - Push Manifests to GitOps Repo]
end

subgraph GitOps["🔄 GitOps Repo"]
    HelmCharts[Helm Charts]
    Argo[Argo CD Controller]
end

subgraph AWS["☁️ AWS Infrastructure"]
    
    subgraph VPC["VPC (Public + Private Subnets)"]
        
        subgraph Public["Public Subnets"]
            ALB[ALB Ingress Controller]
        end
        
        subgraph Private["Private Subnets"]
            
            subgraph EKS["Amazon EKS (Managed Control Plane + Node Groups)"]
                
                subgraph Services["Kubernetes Microservices"]
                    FE[Frontend - Next.js]
                    API[Backend API - FastAPI]
                    AI[AI Analyzer - FastAPI + Bedrock API]
                    Worker[Worker Service - Celery + SQS]
                end
                
                HPA[HPA Autoscaling\nCPU + Custom Metrics]
                Rollouts[Argo Rollouts\nCanary Deployments]
                
            end
            
            Cache[ElastiCache Redis]
            DB[RDS PostgreSQL]
        end
        
        S3[S3 Bucket\nLog Uploads + Storage]
    end
    
    Secrets[AWS Secrets Manager]
    ECR[ECR - Container Registry]
    SQS[SQS Queue]
end

subgraph Observability["📊 Observability"]
    AMP[Amazon Managed Prometheus]
    AMG[Amazon Managed Grafana]
    CW[CloudWatch Logs & Metrics]
    Alerts[SNS Alerts\n(Slack/Email)]
end

Git --> CP
CP --> CB1
CB1 --> CB2
CB2 --> CB3
CB3 --> ECR
CB3 --> CD
CD --> GitOps
GitOps --> Argo
Argo --> EKS

ALB --> FE
FE --> API
API --> Cache
API --> DB
API --> S3
AI --> S3
Worker --> SQS

EKS --> AMP
EKS --> CW
AMP --> AMG
CW --> AMG
AMP --> Alerts
CW --> Alerts

```
