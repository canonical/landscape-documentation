```{note}
You may want to change the default timeout of 30 minutes in RabbitMQ. See {ref}`how-to-configure-rabbitmq`.
```

Run the following commands, replacing `<PASSWORD>` with a password of your choice. You'll need it for later.

```bash
sudo rabbitmqctl add_user landscape <PASSWORD>
sudo rabbitmqctl add_vhost landscape
sudo rabbitmqctl set_permissions -p landscape landscape ".*" ".*" ".*"
sudo rabbitmqctl add_vhost landscape-hostagent
sudo rabbitmqctl set_permissions -p landscape-hostagent landscape ".*" ".*" ".*"
```

To make RabbitMQ listen only on the loopback interface (127.0.0.1), edit the file `/etc/rabbitmq/rabbitmq-env.conf` with the following content:

```ini
NODE_IP_ADDRESS=127.0.0.1
```

Then restart RabbitMQ:

```bash
sudo systemctl restart rabbitmq-server
```
