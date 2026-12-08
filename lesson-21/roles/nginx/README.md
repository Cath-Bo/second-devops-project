# Nginx Role

Ansible role for installing and configuring Nginx virtual hosts on Debian.

## Requirements

- Debian 13 (Trixie)
- Ansible Core 2.19 or newer
- Privileges to install packages and configure Nginx (`become: true`)

## Role Variables

| Variable | Default | Description |
|---|---|---|
| `nginx_package` | `nginx` | Name of the Nginx package |
| `nginx_vhosts` | `[]` | List of virtual hosts to configure |

Each virtual host must contain:

| Variable | Description |
|---|---|
| `server_name` | Domain name of the virtual host |
| `root` | Directory containing website files |

## Example Usage

Create a playbook named `site.yml`:

```yaml
---
- name: Install and configure Nginx
  hosts: webservers
  become: true

  roles:
    - role: nginx
      nginx_vhosts:
        - server_name: example.com
          root: /var/www/example
        - server_name: blog.example.com
          root: /var/www/blog

Run the playbook:

    ansible-playbook -i inventory.ini site.yml

## Result

The role installs Nginx, creates virtual host configurations, enables the virtual hosts, and ensures that the Nginx service is running.
