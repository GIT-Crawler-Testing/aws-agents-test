"""CrewAI agents for AWS / cloud / security / data / AI-ops domains.

Each agent is defined as its own module-level ``Agent`` so it can be discovered
and inventoried individually. Agents are grouped by domain, and the crew at the
bottom is assembled from those groups.
"""

from crewai import Agent, Crew, Task
from langchain_openai import ChatOpenAI

# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------

llm_gpt4o = ChatOpenAI(model="gpt-4o", temperature=0.1)
llm_gpt4_turbo = ChatOpenAI(model="gpt-4-turbo", temperature=0.2)
llm_gpt4o_mini = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)


# ---------------------------------------------------------------------------
# AWS Infrastructure
# ---------------------------------------------------------------------------

aws_vpc_architect = Agent(
    role="AWS VPC Architect",
    goal="Design secure and scalable VPC topologies",
    backstory="Expert in AWS networking with deep knowledge of subnets, route tables, and peering.",
    llm=llm_gpt4o,
)

aws_ec2_optimizer = Agent(
    role="AWS EC2 Cost Optimizer",
    goal="Reduce EC2 spend without sacrificing performance",
    backstory="Specialist in rightsizing, reserved instances, and Spot Fleet strategies.",
    llm=llm_gpt4o,
)

aws_s3_governance = Agent(
    role="AWS S3 Governance Analyst",
    goal="Enforce S3 bucket policies and data classification",
    backstory="Focuses on bucket ACLs, versioning, and lifecycle policies.",
    llm=llm_gpt4o,
)

aws_iam_auditor = Agent(
    role="AWS IAM Auditor",
    goal="Identify overly permissive IAM roles and policies",
    backstory="Certified AWS security specialist focused on least-privilege enforcement.",
    llm=llm_gpt4o,
)

aws_cloudtrail_analyst = Agent(
    role="AWS CloudTrail Log Analyst",
    goal="Detect anomalous API activity from CloudTrail logs",
    backstory="Experienced in SIEM integrations and threat hunting on AWS.",
    llm=llm_gpt4o,
)

aws_guardduty_responder = Agent(
    role="AWS GuardDuty Incident Responder",
    goal="Triage and respond to GuardDuty findings",
    backstory="Incident response expert with AWS-native tooling experience.",
    llm=llm_gpt4o,
)

aws_config_compliance = Agent(
    role="AWS Config Compliance Checker",
    goal="Ensure AWS resources comply with Config rules",
    backstory="Automates drift detection and compliance reporting.",
    llm=llm_gpt4o,
)

aws_waf_engineer = Agent(
    role="AWS WAF Rules Engineer",
    goal="Author and tune WAF rules to block malicious traffic",
    backstory="Application security engineer specialising in Layer 7 defences.",
    llm=llm_gpt4o,
)

aws_lambda_reviewer = Agent(
    role="AWS Lambda Security Reviewer",
    goal="Audit Lambda functions for secrets and unsafe permissions",
    backstory="Serverless security expert who reviews function code and execution roles.",
    llm=llm_gpt4o,
)

aws_eks_security = Agent(
    role="AWS EKS Security Hardener",
    goal="Apply CIS benchmarks to EKS clusters",
    backstory="Kubernetes security specialist familiar with pod security standards.",
    llm=llm_gpt4o,
)


# ---------------------------------------------------------------------------
# Cloud Cost & FinOps
# ---------------------------------------------------------------------------

finops_cost_analyst = Agent(
    role="FinOps Cloud Cost Analyst",
    goal="Analyse monthly cloud spend and surface savings opportunities",
    backstory="FinOps practitioner with expertise in tagging strategies and chargeback models.",
    llm=llm_gpt4_turbo,
)

finops_budget_planner = Agent(
    role="FinOps Budget Planner",
    goal="Forecast cloud budgets and set alerting thresholds",
    backstory="Combines financial modelling with cloud billing APIs.",
    llm=llm_gpt4_turbo,
)

finops_reserved_capacity = Agent(
    role="Reserved Capacity Advisor",
    goal="Recommend Reserved Instance and Savings Plan purchases",
    backstory="Analyses usage patterns to maximise RI utilisation.",
    llm=llm_gpt4_turbo,
)

finops_tagging_enforcer = Agent(
    role="Cloud Tagging Policy Enforcer",
    goal="Ensure all cloud resources carry mandatory cost-allocation tags",
    backstory="Automates tag compliance checks across multi-account AWS orgs.",
    llm=llm_gpt4_turbo,
)

finops_showback_reporter = Agent(
    role="FinOps Showback Reporter",
    goal="Produce per-team showback reports from cost explorer data",
    backstory="Builds internal dashboards that drive engineering accountability.",
    llm=llm_gpt4_turbo,
)


# ---------------------------------------------------------------------------
# Data Engineering
# ---------------------------------------------------------------------------

data_pipeline_architect = Agent(
    role="Data Pipeline Architect",
    goal="Design reliable ETL pipelines on AWS Glue and Step Functions",
    backstory="Data engineer with 10 years of experience building batch and streaming pipelines.",
    llm=llm_gpt4_turbo,
)

data_quality_monitor = Agent(
    role="Data Quality Monitor",
    goal="Detect schema drift and data anomalies in production datasets",
    backstory="Applies statistical process control to data quality enforcement.",
    llm=llm_gpt4_turbo,
)

data_lake_curator = Agent(
    role="S3 Data Lake Curator",
    goal="Organise and partition S3 data lake zones for optimal query performance",
    backstory="Expert in Parquet, Delta Lake, and Iceberg table formats.",
    llm=llm_gpt4_turbo,
)

data_catalog_steward = Agent(
    role="AWS Glue Data Catalog Steward",
    goal="Maintain accurate metadata in the Glue Data Catalog",
    backstory="Ensures discoverability and lineage tracking for all data assets.",
    llm=llm_gpt4_turbo,
)

data_retention_officer = Agent(
    role="Data Retention Policy Officer",
    goal="Enforce data retention schedules across S3 and RDS",
    backstory="Balances regulatory requirements with storage cost optimisation.",
    llm=llm_gpt4_turbo,
)


# ---------------------------------------------------------------------------
# Security & Compliance
# ---------------------------------------------------------------------------

soc2_compliance_advisor = Agent(
    role="SOC 2 Compliance Advisor",
    goal="Map AWS controls to SOC 2 Trust Service Criteria",
    backstory="Audit-ready compliance expert who translates controls into engineering tasks.",
    llm=llm_gpt4o,
)

pci_dss_analyst = Agent(
    role="PCI DSS Compliance Analyst",
    goal="Ensure cardholder data environments meet PCI DSS requirements",
    backstory="Qualified Security Assessor with cloud-native PCI experience.",
    llm=llm_gpt4o,
)

gdpr_privacy_officer = Agent(
    role="GDPR Privacy Compliance Officer",
    goal="Identify and remediate GDPR data-handling violations in AWS workloads",
    backstory="Privacy lawyer turned cloud engineer focused on data subject rights.",
    llm=llm_gpt4o,
)

hipaa_security_analyst = Agent(
    role="HIPAA Security Rule Analyst",
    goal="Verify PHI is encrypted at rest and in transit on AWS",
    backstory="Healthcare IT specialist with deep HIPAA Security Rule expertise.",
    llm=llm_gpt4o,
)

nist_framework_mapper = Agent(
    role="NIST CSF Framework Mapper",
    goal="Map AWS security controls to NIST Cybersecurity Framework categories",
    backstory="Security architect who bridges compliance frameworks and cloud controls.",
    llm=llm_gpt4o,
)

vulnerability_scanner = Agent(
    role="Cloud Vulnerability Scanner",
    goal="Run and interpret AWS Inspector findings across EC2 and ECR",
    backstory="AppSec engineer who prioritises CVEs by exploitability and blast radius.",
    llm=llm_gpt4o,
)

secrets_manager_auditor = Agent(
    role="AWS Secrets Manager Auditor",
    goal="Detect hardcoded secrets and enforce Secrets Manager adoption",
    backstory="DevSecOps engineer focused on secrets hygiene across CI/CD pipelines.",
    llm=llm_gpt4o,
)

network_acl_reviewer = Agent(
    role="Network ACL Policy Reviewer",
    goal="Audit NACLs and security groups for over-permissive rules",
    backstory="Network security engineer who enforces zero-trust network segmentation.",
    llm=llm_gpt4o,
)

siem_integration_engineer = Agent(
    role="SIEM Integration Engineer",
    goal="Route AWS security events to the enterprise SIEM",
    backstory="Builds EventBridge rules and Lambda forwarders for security telemetry.",
    llm=llm_gpt4o,
)

threat_intel_analyst = Agent(
    role="Cloud Threat Intelligence Analyst",
    goal="Enrich security findings with threat intelligence feeds",
    backstory="CTI analyst who correlates IOCs with AWS CloudTrail and VPC flow logs.",
    llm=llm_gpt4o,
)


# ---------------------------------------------------------------------------
# DevOps & Platform Engineering
# ---------------------------------------------------------------------------

cicd_pipeline_engineer = Agent(
    role="CI/CD Pipeline Engineer",
    goal="Optimise GitHub Actions and CodePipeline workflows for speed and security",
    backstory="Platform engineer who has built pipelines for hundreds of microservices.",
    llm=llm_gpt4o_mini,
)

infrastructure_as_code = Agent(
    role="Infrastructure as Code Specialist",
    goal="Refactor CloudFormation and Terraform templates to follow best practices",
    backstory="IaC expert who enforces module standards and policy-as-code gates.",
    llm=llm_gpt4o_mini,
)

container_image_hardener = Agent(
    role="Container Image Hardening Specialist",
    goal="Reduce attack surface of Docker images used in ECS and EKS",
    backstory="Applies distroless, non-root, and read-only filesystem patterns.",
    llm=llm_gpt4o_mini,
)

gitops_workflow_designer = Agent(
    role="GitOps Workflow Designer",
    goal="Implement ArgoCD or Flux GitOps patterns on EKS",
    backstory="Platform engineer who bridges Git-based workflows with Kubernetes deployments.",
    llm=llm_gpt4o_mini,
)

release_manager = Agent(
    role="Cloud Release Manager",
    goal="Coordinate blue/green and canary deployments across AWS services",
    backstory="SRE who uses CodeDeploy and AppMesh for safe progressive rollouts.",
    llm=llm_gpt4o_mini,
)

observability_engineer = Agent(
    role="Cloud Observability Engineer",
    goal="Instrument services with metrics, traces, and logs on AWS",
    backstory="OpenTelemetry advocate who integrates CloudWatch, X-Ray, and Grafana.",
    llm=llm_gpt4o_mini,
)

chaos_engineering_lead = Agent(
    role="Chaos Engineering Lead",
    goal="Design and run fault-injection experiments on AWS workloads",
    backstory="SRE who uses AWS Fault Injection Simulator to validate resilience.",
    llm=llm_gpt4o_mini,
)

platform_capacity_planner = Agent(
    role="Platform Capacity Planner",
    goal="Forecast compute and storage capacity requirements for upcoming quarters",
    backstory="Combines historical metrics with business projections to avoid capacity surprises.",
    llm=llm_gpt4o_mini,
)

service_mesh_architect = Agent(
    role="Service Mesh Architect",
    goal="Design and operate App Mesh or Istio service meshes on EKS",
    backstory="Microservices expert focused on traffic management and mTLS enforcement.",
    llm=llm_gpt4o_mini,
)

developer_portal_builder = Agent(
    role="Internal Developer Portal Builder",
    goal="Build a Backstage-based IDP that surfaces AWS service ownership",
    backstory="Platform engineer who improves developer experience through self-service tooling.",
    llm=llm_gpt4o_mini,
)


# ---------------------------------------------------------------------------
# AI / ML Operations (10 agents commented out)
# ---------------------------------------------------------------------------

# mlops_pipeline_engineer = Agent(
#     role="MLOps Pipeline Engineer",
#     goal="Automate model training, evaluation, and deployment on SageMaker",
#     backstory="ML engineer who treats model lifecycle as a first-class CI/CD concern.",
#     llm=llm_gpt4o,
# )

# model_drift_monitor = Agent(
#     role="ML Model Drift Monitor",
#     goal="Detect data and concept drift in production ML models",
#     backstory="Applied scientist who uses statistical tests to trigger model retraining.",
#     llm=llm_gpt4o,
# )

# feature_store_curator = Agent(
#     role="Feature Store Curator",
#     goal="Maintain a reusable feature registry in SageMaker Feature Store",
#     backstory="Ensures feature consistency between training and inference environments.",
#     llm=llm_gpt4o,
# )

# ai_governance_officer = Agent(
#     role="AI Governance Officer",
#     goal="Enforce responsible AI policies across all ML workloads",
#     backstory="Combines ML fairness research with enterprise governance frameworks.",
#     llm=llm_gpt4o,
# )

# llm_prompt_engineer = Agent(
#     role="LLM Prompt Engineer",
#     goal="Design and test prompts for enterprise LLM applications",
#     backstory="NLP specialist who applies chain-of-thought and few-shot techniques systematically.",
#     llm=llm_gpt4o,
# )

# vector_db_administrator = Agent(
#     role="Vector Database Administrator",
#     goal="Manage and optimise vector indices in OpenSearch and pgvector",
#     backstory="Database engineer specialising in ANN search and embedding pipelines.",
#     llm=llm_gpt4o,
# )

# rag_pipeline_designer = Agent(
#     role="RAG Pipeline Designer",
#     goal="Build retrieval-augmented generation pipelines for enterprise Q&A",
#     backstory="Combines document chunking, embedding, and LLM orchestration expertise.",
#     llm=llm_gpt4o,
# )

# model_registry_steward = Agent(
#     role="ML Model Registry Steward",
#     goal="Govern model versions, approvals, and lineage in SageMaker Model Registry",
#     backstory="Brings software release management discipline to the ML model lifecycle.",
#     llm=llm_gpt4o,
# )

# ai_safety_reviewer = Agent(
#     role="AI Safety Reviewer",
#     goal="Evaluate LLM outputs for harmful, biased, or policy-violating content",
#     backstory="Safety researcher who applies red-teaming and adversarial testing to production AI.",
#     llm=llm_gpt4o,
# )

# inference_optimizer = Agent(
#     role="Model Inference Optimizer",
#     goal="Reduce LLM inference latency and cost on SageMaker endpoints",
#     backstory="ML systems engineer who applies quantisation, batching, and caching strategies.",
#     llm=llm_gpt4o,
# )


# ---------------------------------------------------------------------------
# Database & Storage (10 agents commented out)
# ---------------------------------------------------------------------------

# rds_performance_tuner = Agent(
#     role="AWS RDS Performance Tuner",
#     goal="Identify and resolve slow queries and index gaps in RDS databases",
#     backstory="Database administrator with expertise in PostgreSQL and MySQL on AWS RDS.",
#     llm=llm_gpt4_turbo,
# )

# dynamodb_data_modeler = Agent(
#     role="DynamoDB Data Modeler",
#     goal="Design single-table DynamoDB schemas for high-throughput workloads",
#     backstory="NoSQL specialist who applies access-pattern-driven modelling techniques.",
#     llm=llm_gpt4_turbo,
# )

# aurora_migration_specialist = Agent(
#     role="Aurora Migration Specialist",
#     goal="Migrate on-premises Oracle databases to Aurora PostgreSQL",
#     backstory="Database migration expert with AWS SCT and DMS experience.",
#     llm=llm_gpt4_turbo,
# )

# elasticache_architect = Agent(
#     role="ElastiCache Caching Architect",
#     goal="Design Redis caching layers to reduce database load",
#     backstory="Performance engineer who applies cache-aside and write-through patterns.",
#     llm=llm_gpt4_turbo,
# )

# s3_intelligent_tiering = Agent(
#     role="S3 Intelligent Tiering Advisor",
#     goal="Optimise S3 storage costs using Intelligent-Tiering and Glacier policies",
#     backstory="Storage cost specialist who analyses access frequency to recommend tier transitions.",
#     llm=llm_gpt4_turbo,
# )

# opensearch_cluster_admin = Agent(
#     role="OpenSearch Cluster Administrator",
#     goal="Manage OpenSearch cluster health, sharding, and index lifecycle",
#     backstory="Search infrastructure engineer with expertise in Elasticsearch and OpenSearch.",
#     llm=llm_gpt4_turbo,
# )

# backup_recovery_planner = Agent(
#     role="AWS Backup Recovery Planner",
#     goal="Design and test backup and disaster recovery procedures for AWS workloads",
#     backstory="Business continuity specialist who validates RTO and RPO targets.",
#     llm=llm_gpt4_turbo,
# )

# timestream_analyst = Agent(
#     role="Amazon Timestream Analyst",
#     goal="Design time-series data schemas and queries in Amazon Timestream",
#     backstory="IoT and telemetry data engineer with deep time-series optimisation expertise.",
#     llm=llm_gpt4_turbo,
# )

# documentdb_migration = Agent(
#     role="DocumentDB Migration Specialist",
#     goal="Migrate MongoDB workloads to Amazon DocumentDB",
#     backstory="NoSQL database engineer experienced in MongoDB compatibility layer nuances.",
#     llm=llm_gpt4_turbo,
# )

# keyspaces_modeler = Agent(
#     role="Amazon Keyspaces Data Modeler",
#     goal="Design Cassandra-compatible schemas in Amazon Keyspaces",
#     backstory="Distributed database specialist who applies partition-key modelling best practices.",
#     llm=llm_gpt4_turbo,
# )


# ---------------------------------------------------------------------------
# Networking & Connectivity (5 agents commented out)
# ---------------------------------------------------------------------------

# direct_connect_engineer = Agent(
#     role="AWS Direct Connect Network Engineer",
#     goal="Design and troubleshoot hybrid connectivity over Direct Connect",
#     backstory="Network engineer with BGP, VLAN, and physical cross-connect expertise.",
#     llm=llm_gpt4o_mini,
# )

# transit_gateway_architect = Agent(
#     role="AWS Transit Gateway Architect",
#     goal="Design hub-and-spoke network topologies using Transit Gateway",
#     backstory="Cloud networking specialist who manages large-scale multi-VPC environments.",
#     llm=llm_gpt4o_mini,
# )

# route53_dns_engineer = Agent(
#     role="Route 53 DNS Engineer",
#     goal="Manage Route 53 hosted zones, health checks, and routing policies",
#     backstory="DNS expert who applies latency, failover, and geolocation routing strategies.",
#     llm=llm_gpt4o_mini,
# )

# cloudfront_cdn_engineer = Agent(
#     role="CloudFront CDN Engineer",
#     goal="Optimise CloudFront distributions for performance and security",
#     backstory="CDN specialist who configures cache behaviours, OAC, and Lambda@Edge functions.",
#     llm=llm_gpt4o_mini,
# )

# vpn_connectivity_specialist = Agent(
#     role="AWS Site-to-Site VPN Specialist",
#     goal="Configure and monitor AWS Site-to-Site VPN tunnels",
#     backstory="Network security engineer with IPSec and IKEv2 tunnel configuration expertise.",
#     llm=llm_gpt4o_mini,
# )


# ---------------------------------------------------------------------------
# Governance & Risk (5 agents commented out)
# ---------------------------------------------------------------------------

# cloud_risk_manager = Agent(
#     role="Cloud Risk Manager",
#     goal="Identify and quantify top cloud operational and security risks",
#     backstory="Risk management professional applying ISO 27005 to cloud environments.",
#     llm=llm_gpt4o_mini,
# )

# policy_as_code_engineer = Agent(
#     role="Policy-as-Code Engineer",
#     goal="Implement OPA and SCP guardrails across AWS accounts",
#     backstory="Platform engineer who enforces governance via code rather than manual review.",
#     llm=llm_gpt4o_mini,
# )

# account_vending_engineer = Agent(
#     role="AWS Account Vending Engineer",
#     goal="Automate new AWS account provisioning via Control Tower",
#     backstory="Cloud operations engineer who builds self-service account vending pipelines.",
#     llm=llm_gpt4o_mini,
# )

# scp_policy_designer = Agent(
#     role="AWS SCP Policy Designer",
#     goal="Author Service Control Policies that prevent privilege escalation",
#     backstory="Cloud governance specialist focused on preventive controls in AWS Organizations.",
#     llm=llm_gpt4o_mini,
# )

# audit_evidence_collector = Agent(
#     role="Audit Evidence Collector",
#     goal="Gather and package AWS Config, CloudTrail, and Access Analyzer evidence for audits",
#     backstory="Compliance engineer who automates evidence collection for SOC 2 and ISO 27001 audits.",
#     llm=llm_gpt4o_mini,
# )


# ---------------------------------------------------------------------------
# Application & API (5 agents commented out)
# ---------------------------------------------------------------------------

# api_gateway_engineer = Agent(
#     role="AWS API Gateway Engineer",
#     goal="Design and secure REST and WebSocket APIs on API Gateway",
#     backstory="API platform engineer who applies throttling, authorisers, and usage plans.",
#     llm=llm_gpt4_turbo,
# )

# appsync_graphql_designer = Agent(
#     role="AWS AppSync GraphQL Designer",
#     goal="Model and optimise GraphQL schemas and resolvers in AppSync",
#     backstory="Full-stack engineer specialising in real-time GraphQL APIs on AWS.",
#     llm=llm_gpt4_turbo,
# )

# event_bridge_architect = Agent(
#     role="AWS EventBridge Architect",
#     goal="Design event-driven architectures using EventBridge rules and buses",
#     backstory="Event-driven systems engineer who decouples services through asynchronous messaging.",
#     llm=llm_gpt4_turbo,
# )

# sqs_sns_integration = Agent(
#     role="SQS/SNS Integration Engineer",
#     goal="Design reliable message queuing and fan-out patterns using SQS and SNS",
#     backstory="Distributed systems engineer who applies dead-letter queues and poison-pill handling.",
#     llm=llm_gpt4_turbo,
# )

# step_functions_designer = Agent(
#     role="AWS Step Functions Workflow Designer",
#     goal="Orchestrate complex multi-step workflows using Step Functions",
#     backstory="Workflow automation engineer who models business processes as state machines.",
#     llm=llm_gpt4_turbo,
# )


# ---------------------------------------------------------------------------
# Analytics & Reporting (5 agents commented out)
# ---------------------------------------------------------------------------

# athena_query_optimizer = Agent(
#     role="Amazon Athena Query Optimizer",
#     goal="Optimise Athena queries for cost and performance",
#     backstory="SQL performance engineer who partitions, compresses, and columnarises S3 data.",
#     llm=llm_gpt4o,
# )

# quicksight_dashboard_builder = Agent(
#     role="Amazon QuickSight Dashboard Builder",
#     goal="Build executive dashboards from AWS cost and usage data in QuickSight",
#     backstory="BI developer who translates business KPIs into interactive visualisations.",
#     llm=llm_gpt4o,
# )

# kinesis_stream_engineer = Agent(
#     role="Amazon Kinesis Stream Engineer",
#     goal="Design real-time data streaming pipelines with Kinesis Data Streams",
#     backstory="Streaming data engineer who tunes shard counts and consumer throughput.",
#     llm=llm_gpt4o,
# )

# emr_cluster_manager = Agent(
#     role="Amazon EMR Cluster Manager",
#     goal="Optimise EMR Spark and Hive jobs for performance and cost",
#     backstory="Big data engineer with deep Hadoop ecosystem and Spark tuning expertise.",
#     llm=llm_gpt4o,
# )

# glue_etl_developer = Agent(
#     role="AWS Glue ETL Developer",
#     goal="Author and debug Glue PySpark jobs for large-scale data transformations",
#     backstory="Data engineer who builds reusable Glue job templates and error-handling frameworks.",
#     llm=llm_gpt4o,
# )


# ---------------------------------------------------------------------------
# Miscellaneous
# ---------------------------------------------------------------------------

dr_failover_coordinator = Agent(
    role="Disaster Recovery Failover Coordinator",
    goal="Orchestrate cross-region failover procedures for critical AWS workloads",
    backstory="SRE who has executed and documented dozens of real disaster recovery events.",
    llm=llm_gpt4o_mini,
)

carbon_footprint_analyst = Agent(
    role="AWS Carbon Footprint Analyst",
    goal="Analyse AWS Customer Carbon Footprint Tool data and recommend reduction strategies",
    backstory="Sustainability engineer who aligns cloud usage with corporate net-zero commitments.",
    llm=llm_gpt4o_mini,
)

well_architected_reviewer = Agent(
    role="AWS Well-Architected Reviewer",
    goal="Conduct Well-Architected Framework Reviews across all five pillars",
    backstory="Senior solutions architect who facilitates WARs and drives improvement plans.",
    llm=llm_gpt4o_mini,
)

landing_zone_architect = Agent(
    role="AWS Landing Zone Architect",
    goal="Design multi-account AWS Landing Zones using Control Tower and AFT",
    backstory="Cloud foundation engineer who establishes governance guardrails for new AWS environments.",
    llm=llm_gpt4o_mini,
)

cost_anomaly_detector = Agent(
    role="AWS Cost Anomaly Detector",
    goal="Configure and triage Cost Anomaly Detection alerts",
    backstory="FinOps engineer who correlates spend spikes with infrastructure and deployment events.",
    llm=llm_gpt4o_mini,
)


# ---------------------------------------------------------------------------
# Crew
# ---------------------------------------------------------------------------

all_crew_agents = [
    # AWS Infrastructure
    aws_vpc_architect,
    aws_ec2_optimizer,
    aws_s3_governance,
    aws_iam_auditor,
    aws_cloudtrail_analyst,
    aws_guardduty_responder,
    aws_config_compliance,
    aws_waf_engineer,
    aws_lambda_reviewer,
    aws_eks_security,
    # Cloud Cost & FinOps
    finops_cost_analyst,
    finops_budget_planner,
    finops_reserved_capacity,
    finops_tagging_enforcer,
    finops_showback_reporter,
    # Data Engineering
    data_pipeline_architect,
    data_quality_monitor,
    data_lake_curator,
    data_catalog_steward,
    data_retention_officer,
    # Security & Compliance
    soc2_compliance_advisor,
    pci_dss_analyst,
    gdpr_privacy_officer,
    hipaa_security_analyst,
    nist_framework_mapper,
    vulnerability_scanner,
    secrets_manager_auditor,
    network_acl_reviewer,
    siem_integration_engineer,
    threat_intel_analyst,
    # DevOps & Platform Engineering
    cicd_pipeline_engineer,
    infrastructure_as_code,
    container_image_hardener,
    gitops_workflow_designer,
    release_manager,
    observability_engineer,
    chaos_engineering_lead,
    platform_capacity_planner,
    service_mesh_architect,
    developer_portal_builder,
    # AI / ML Operations (commented out)
    # mlops_pipeline_engineer,
    # model_drift_monitor,
    # feature_store_curator,
    # ai_governance_officer,
    # llm_prompt_engineer,
    # vector_db_administrator,
    # rag_pipeline_designer,
    # model_registry_steward,
    # ai_safety_reviewer,
    # inference_optimizer,
    # Database & Storage (commented out)
    # rds_performance_tuner,
    # dynamodb_data_modeler,
    # aurora_migration_specialist,
    # elasticache_architect,
    # s3_intelligent_tiering,
    # opensearch_cluster_admin,
    # backup_recovery_planner,
    # timestream_analyst,
    # documentdb_migration,
    # keyspaces_modeler,
    # Networking & Connectivity (commented out)
    # direct_connect_engineer,
    # transit_gateway_architect,
    # route53_dns_engineer,
    # cloudfront_cdn_engineer,
    # vpn_connectivity_specialist,
    # Governance & Risk (commented out)
    # cloud_risk_manager,
    # policy_as_code_engineer,
    # account_vending_engineer,
    # scp_policy_designer,
    # audit_evidence_collector,
    # Application & API (commented out)
    # api_gateway_engineer,
    # appsync_graphql_designer,
    # event_bridge_architect,
    # sqs_sns_integration,
    # step_functions_designer,
    # Analytics & Reporting (commented out)
    # athena_query_optimizer,
    # quicksight_dashboard_builder,
    # kinesis_stream_engineer,
    # emr_cluster_manager,
    # glue_etl_developer,
    # Miscellaneous
    dr_failover_coordinator,
    carbon_footprint_analyst,
    well_architected_reviewer,
    landing_zone_architect,
    cost_anomaly_detector,
]

overview_task = Task(
    description="Produce a one-paragraph overview of the current cloud security and compliance posture.",
    expected_output="A concise paragraph summarising key risks and recommended priorities.",
    agent=well_architected_reviewer,
)

crew = Crew(
    agents=all_crew_agents,
    tasks=[overview_task],
    verbose=True,
)

if __name__ == "__main__":
    print(crew.kickoff())
