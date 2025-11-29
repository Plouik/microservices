FROM hashicorp/consul:latest


COPY bootstrap/* /tmp/bootstrap/
RUN chmod 755 /tmp/bootstrap/* && dos2unix /tmp/bootstrap/*
CMD /tmp/bootstrap/start.sh
