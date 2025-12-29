# Usage

## Run a Deployment

- Configure host vars in `host_vars/`.
- Run the main playbook:
  - `ansible-playbook -i inventories/staging/hosts.yml playbooks/configure.yml`

## Generate an ISO

- Provide required variables:
  - `os_family`, `os_version`, `source_iso`, `answer_file`, `output_iso`.
- Example:
  - `ansible-playbook playbooks/iso_build.yml -e "os_family=rhel os_version=8.10 source_iso=/isos/rhel.iso answer_file=ks.cfg output_iso=rhel8-unattended.iso"`

## Build a Disk Image

- Provide required variables:
  - `os_family`, `os_version`, `image_build_method`, `output_image`.
- Example:
  - `ansible-playbook playbooks/image_build.yml -e "os_family=sles os_version=12 image_build_method=virtual output_image=sles12.raw"`

## CI Controls

The following jobs are optional and controlled by variables:

- `RUN_MOLECULE=true` to run Molecule.
- `RUN_ROBOT=true` to run Robot Framework tests.
- `RUN_TESTINFRA=true` to run Testinfra tests.
- `RUN_COMPLIANCE=true` to run OpenSCAP checks.
- `RUN_PXE_VALIDATE=true` to render and validate PXE outputs.
- `RUN_ISO_BUILD=true` to build unattended ISO artifacts.
- `RUN_PACKER=true` to build Packer images (RHEL + SLES).
- `RUN_VSPHERE=true` to validate vSphere deployments.
