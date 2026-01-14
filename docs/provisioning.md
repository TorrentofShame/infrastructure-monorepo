# Provisioning (Phase 3)

## ISO Build

Use `playbooks/iso_build.yml` to create unattended ISO images.

Artifact layout:

- Output directory: `iso_output_dir` (default: `artifacts/iso-output`)
- Naming: `<hostname>.iso` or `output_iso` value
- Example path: `artifacts/iso-output/web01.iso`
Work directory:

- `iso_work_dir` (default: `artifacts/iso-work`)

When `host_name` is provided, the ISO embeds an offline Ansible bundle under `/infra` and runs the host's roles post-install.

Required variables:

- `os_family` (rhel|sles)
- `os_version`
- `source_iso`
- `output_iso`

Optional:

- `kickstart_template` / `autoyast_template`
- `bios_boot_image`, `boot_catalog`, `efi_boot_image`
- `storage` map to define disks/partitions (including LUKS)
- `host_name` to load per-host storage from `host_vars/<host>.yml`

## PXE/iPXE

Use `playbooks/pxe_install.yml` to generate per-host iPXE configs.

Artifact layout (served from the PXE web root):

- Base URL: `pxe_server_url` (default: `http://pxe.example.local`)
- Filesystem root: `pxe_output_dir` (default: `/srv/pxe`)
- iPXE configs: `/srv/pxe/<host>.ipxe`
- Kickstarts: `/srv/pxe/ks/<host>.cfg` (RHEL)
- AutoYaST: `/srv/pxe/autoyast/<host>.xml` (SLES)

The playbook:

- Writes to `pxe_output_dir`
- Uses `host_vars/<host>.yml` `pxe` settings and `pxe_server_url`
- Generates per-host answer files under `ks/` (RHEL) or `autoyast/` (SLES)
- Uses `storage` from each host if defined, otherwise defaults from `group_vars/all.yml`

## Image Build (Packer)

Use `playbooks/image_build.yml` with `image_build_method=packer`.

Artifact layout:

- Output directory: `image_output_dir` (default: `/tmp/image-output`)
- Naming: `output_image` value, stored under the output dir
- Example path: `/tmp/image-output/web01`

Required:

- `source_iso`
- `output_image`

Template lives at `packer/template.pkr.hcl`.

By default the playbook renders a Kickstart/AutoYaST answer file into a temp dir and passes it to Packer.

If `host_name` points to a host with `deploy_method: iscsi_image`, the host's Ansible roles are applied during the Packer build.

### Per-host storage

Use `host_name` to load per-host storage (falls back to `group_vars/all.yml` defaults if omitted).

Example:

```
ansible-playbook playbooks/iso_build.yml -e "host_name=web01 os_family=rhel os_version=8.10 source_iso=/isos/rhel.iso output_iso=web01.iso"
```

```
ansible-playbook playbooks/image_build.yml -e "host_name=web01 image_build_method=packer os_family=rhel os_version=8.10 source_iso=/isos/rhel.iso output_image=web01"
```

```
ansible-playbook playbooks/pxe_install.yml -i inventories/staging/hosts.yml -e "pxe_output_dir=/srv/pxe"
```

## CI Jobs

- `RUN_ISO_BUILD=true` to build an unattended ISO (requires `xorriso`).
- `RUN_PACKER=true` to build a disk image via Packer.

## vSphere

Use `playbooks/vsphere_deploy.yml` to provision VMs.

Requires:

- `vsphere.user` / `vsphere.password` (vault)
- `host_vars/<host>.yml` `vsphere.template`
