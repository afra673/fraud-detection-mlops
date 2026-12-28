terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.38"
    }
  }
}
provider "kubernetes" {
  config_path    = "~/.kube/config"
  config_context = "minikube"
}
resource "kubernetes_deployment_v1" "api" {
  metadata { name = "fraud-api" }
  spec {
    replicas = 3
    selector { match_labels = { app = "fraud-api" } }
    template {
      metadata { labels = { app = "fraud-api" } }
      spec {
        container {
          name              = "api"
          image             = "fraud-api:v1"
          image_pull_policy = "Never"
          port { container_port = 8000 }
        }
      }
    }
  }
}
resource "kubernetes_service_v1" "api" {
  metadata { name = "fraud-api" }
  spec {
    selector = { app = "fraud-api" }
    port {
      port        = 80
      target_port = 8000
    }
  }
}