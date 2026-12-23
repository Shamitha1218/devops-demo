terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_image" "notes_app" {
  name = "shamitha1812/notes-app:latest"
}

resource "docker_container" "notes_api" {
  name  = "notes-api-terraform"
  image = docker_image.notes_app.image_id

  ports {
    internal = 5000
    external = 5000
  }
}
