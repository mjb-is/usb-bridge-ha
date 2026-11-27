FROM alpine:3.21
ARG TARGETARCH
RUN apk add --no-cache kmod jq
COPY bin/usbbridge-${TARGETARCH} /usr/bin/usbbridge
COPY run.sh /run.sh
RUN chmod +x /run.sh /usr/bin/usbbridge
CMD ["/run.sh"]
