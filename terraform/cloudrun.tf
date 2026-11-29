variable "region" {
  type    = string
  default = "europe-west1"
}

variable "image" {
  type = string
}

resource "google_cloud_run_v2_service" "orders_api" {
  name     = "orders-api"
  location = var.region

  template {
    scaling {
      max_instance_count = 1
    }

    containers {
      image = var.image

      resources {
        limits = {
          memory = "128Mi"
          cpu    = "1"
        }
      }
    }
  }
}
