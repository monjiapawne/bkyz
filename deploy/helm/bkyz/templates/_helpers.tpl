{{- define "bkyz.db.url" -}}
{{- $host := .Values.database.host | default (printf "%s-db" .Release.Name) -}}
{{- printf "postgresql+psycopg://%s:$(POSTGRES_PASSWORD)@%s:%v/%s"
      .Values.database.user $host .Values.database.port .Values.database.name -}}
{{- end }}