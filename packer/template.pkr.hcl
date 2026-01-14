packer {
  required_plugins {
    qemu = {
      source  = "github.com/hashicorp/qemu"
      version = ">= 1.0.0"
    }
  }
}

variable "iso_path" { type = string }
variable "os_family" { type = string }
variable "os_version" { type = string }
variable "answer_file" { type = string }
variable "output_dir" { type = string }
variable "ansible_enabled" { type = bool, default = false }
variable "ansible_playbook" { type = string, default = "" }
variable "ansible_extra_vars_file" { type = string, default = "" }

locals {
  boot_command = var.os_family == "sles" ? [
    "<esc><wait>",
    "linux autoyast=http://{{ .HTTPIP }}:{{ .HTTPPort }}/{{ var.answer_file }}<enter><wait>"
  ] : [
    "<esc><wait>",
    "linux inst.ks=http://{{ .HTTPIP }}:{{ .HTTPPort }}/{{ var.answer_file }}<enter><wait>"
  ]
}

source "qemu" "linux" {
  iso_url           = var.iso_path
  output_directory  = var.output_dir
  shutdown_command  = "shutdown -h now"
  disk_size         = "20G"
  headless          = true
  http_directory    = "."
  boot_wait         = "5s"
  boot_command      = local.boot_command
  qemuargs          = [["-m", "2048"], ["-smp", "2"]]
}

build {
  sources = ["source.qemu.linux"]

  dynamic "provisioner" {
    for_each = var.ansible_enabled ? [1] : []
    content {
      type           = "ansible"
      playbook_file  = var.ansible_playbook
      extra_arguments = [
        "--extra-vars",
        "@${var.ansible_extra_vars_file}",
      ]
    }
  }
}
