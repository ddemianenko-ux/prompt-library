## AI Response

```bash
#!/bin/bash
DATE=$(date +%F)

pg_dump mydb > backup-$DATE.sql

find /backups -mtime +7 -delete