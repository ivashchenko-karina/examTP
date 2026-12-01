terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 4.7.0"
    }
  }
}

provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

resource "docker_image" "fibonacci" {
  name         = "ivashchenkok/examtp:latest"
  keep_locally = true
}

resource "docker_container" "fibonacci" {
  name       = "examtp-terraform"
  image      = docker_image.fibonacci.image_id
  stdin_open = true
  tty        = true
}