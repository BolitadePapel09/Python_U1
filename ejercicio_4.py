logs = [
    ("192.168.1.1", "/home", "Chrome"),
    ("192.168.1.2", "/login", "Firefox"),
    ("192.168.1.1", "/dashboard", "Chrome"),
    ("192.168.1.3", "/home", "Edge"),
    ("192.168.1.2", "/home", "Firefox")
]

#
urls_por_ip = {}

for ip, url, navegador in logs:
    if ip not in urls_por_ip:
        urls_por_ip[ip] = set()
    urls_por_ip[ip].add(url)

print(urls_por_ip)


#

visitas_por_url = {}

for ip, url, navegador in logs:
    if url in visitas_por_url:
        visitas_por_url[url] += 1
    else:
        visitas_por_url[url] = 1

print(visitas_por_url)

#

uso_navegadores = {}

for ip, url, navegador in logs:
    if navegador in uso_navegadores:
        uso_navegadores[navegador] += 1
    else:
        uso_navegadores[navegador] = 1

navegador_mas_usado = max(
    uso_navegadores,
    key=uso_navegadores.get
)

print("Navegador más utilizado:", navegador_mas_usado)

#

ips_unicas = set()

for ip, url, navegador in logs:
    ips_unicas.add(ip)

lista_ips_ordenadas = sorted(ips_unicas)
print(lista_ips_ordenadas)

#

