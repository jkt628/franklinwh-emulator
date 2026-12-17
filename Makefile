export SHELL:=/bin/bash
IP:=$(shell ip route get 1.1.1.1 | sed 's/.*src //; s/ .*//; q')

.PHONY: debug install check clean redirect serve show

CA:=franklinwh-emulator.dev
SERVER:=energy.franklinwh.com
all: ${SERVER}.crt
install: pyproject.toml
	pip install -e .

.PRECIOUS: ${SERVER}.key ${CA}.key
${SERVER}.crt: ${SERVER}.csr openssl.conf ${CA}.key ${CA}.crt
	openssl x509 -req -CAcreateserial -CA $(word 4,$^) -CAkey $(word 3,$^) -days 365 -out $@ -in $(word 1,$^) -extfile $(word 2,$^) # section server
${CA}.crt: ${CA}.key openssl.conf
	openssl req -x509 -new -key $(word 1,$^) -sha256 -days 365 -out $@ -config $(word 2,$^) -subj /CN=$(basename ${@F}) # section CA
%.key: Makefile
	openssl genrsa -out $@ 2048
%.csr: %.key openssl.conf
	openssl req -new -key $(word 1,$^) -config $(word 2,$^) -out $@ -subj /CN=$(basename ${@F}) # section signer
%.crt: %.csr %.key %.conf
check:: ${SERVER}.crt ${CA}.crt
	openssl crl2pkcs7 -nocrl -certfile <(cat $^) | openssl pkcs7 -print_certs -text -noout

MODE:=insert
redirect:
	-for chain in PREROUTING OUTPUT; do sudo iptables -t nat --${MODE} $$chain -d ${IP} -p tcp --dport 443 -j DNAT --to-destination ${IP}:4443; done

serve: all
	python3 ${PYTHONFLAGS} -m emulator
debug: PYTHONFLAGS=-m pdb
debug: serve

show:
	@echo ${${VAR}}

clean: MODE=delete
clean: redirect
	rm -f *.crt *.csr *.key *.srl
