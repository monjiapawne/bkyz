{{- define "bkyz.db.url" -}}
{{- printf "postgresql+psycopg://%s:$(POSTGRES_PASSWORD)@%s:%v/%s"
      .Values.database.user
      .Values.database.host
      .Values.database.port
      .Values.database.name -}}
{{- end }}


{{- define "bkyz.api.labels" -}}
app: {{ .Release.Name }}-api
{{- end }}

{{- define "bkyz.ui.labels" -}}
app: {{ .Release.Name }}-ui
{{- end }}