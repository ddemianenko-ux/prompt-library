## AI Response

```yaml
version: '3'

services:
  postgres:
    image: postgres:15

  backend:
    build: ./backend

  frontend:
    build: ./frontend