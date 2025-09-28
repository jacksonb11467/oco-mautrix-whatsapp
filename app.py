import subprocess
import os
import yaml

# Create config from environment
config = {
    'homeserver': {
        'address': 'http://localhost:8008',
        'domain': 'localhost'
    },
    'appservice': {
        'address': 'http://localhost:29318',
        'hostname': '0.0.0.0',
        'port': 29318,
        'database': {
            'type': 'postgres',
            'uri': os.environ.get('DATABASE_URL')
        }
    },
    'bridge': {
        'permissions': {'*': 'relay'}
    },
    'whatsapp': {
        'os_name': 'OCO Platform',
        'browser_name': 'Chrome'
    }
}

with open('/tmp/config.yaml', 'w') as f:
    yaml.dump(config, f)

# Run mautrix-whatsapp
subprocess.run(['mautrix-whatsapp', '-c', '/tmp/config.yaml'])
