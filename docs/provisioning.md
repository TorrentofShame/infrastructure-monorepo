# Provisioning (Phase 3)

## ISO Build

Use `playbooks/iso_build.yml` to create unattended ISO images.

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

- Outputs to `/tmp/pxe-output` by default
- Uses `host_vars/<host>.yml` `pxe` settings and `pxe_server_url`
- Generates per-host answer files under `ks/` (RHEL) or `autoyast/` (SLES)
- Uses `storage` from each host if defined, otherwise defaults from `group_vars/all.yml`

## Image Build (Packer)

Use `playbooks/image_build.yml` with `image_build_method=packer`.

Required:

- `source_iso`
- `output_image`

Template lives at `packer/template.pkr.hcl`.

By default the playbook renders a Kickstart/AutoYaST answer file into a temp dir and passes it to Packer.

### Per-host storage

Use `host_name` to load per-host storage (falls back to `group_vars/all.yml` defaults if omitted).

Example:

```
ansible-playbook playbooks/iso_build.yml -e "host_name=web01 os_family=rhel os_version=8.10 source_iso=/isos/rhel.iso output_iso=web01.iso"
```

```
ansible-playbook playbooks/image_build.yml -e "host_name=web01 image_build_method=packer os_family=rhel os_version=8.10 source_iso=/isos/rhel.iso output_image=web01"
```

## CI Jobs

- `RUN_ISO_BUILD=true` to build an unattended ISO (requires `xorriso`).
- `RUN_PACKER=true` to build a disk image via Packer.

## vSphere

Use `playbooks/vsphere_deploy.yml` to provision VMs.

Requires:

- `vsphere.user` / `vsphere.password` (vault)
- `host_vars/<host>.yml` `vsphere.template`
