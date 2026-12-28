start-bootstrap-server:
	docker compose up -d

kill-bootstrap-server:
	docker compose down

run-cafe: start-bootstrap-server
	uv run cafe.py

run-consumer: start-bootstrap-server
	uv run consumer.py

run-producer: start-bootstrap-server
	uv run customer.py