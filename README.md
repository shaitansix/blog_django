# Mi Blog

Aplicación web desarrollada con Django bajo arquitectura monolítica basada en el patrón MVT (Model–View–Template). El sistema permite la gestión de publicaciones y comentarios con autenticación de usuarios, control de permisos y buenas prácticas de seguridad.

---

## Proyecto Completo

Este repositorio contiene la aplicación completa `(frontend y backend integrados)` desarrollada con Django.

Incluye sistema de autenticación personalizado, gestión de permisos por autor y administración de contenido mediante panel administrativo.

Video demostración: [Mi Blog - Video](https://www.youtube.com/watch?v=i0uX8XCRfmk)  
Repositorio: [Mi Blog - Código](https://github.com/shaitansix/blog_django)  
Demo en producción: [Mi Blog](https://blog-django-lcpe.onrender.com)

---

## Arquitectura del Sistema

Descripción general de la arquitectura del proyecto:

- **Framework:** Django  
- **Arquitectura:** Monolítica (MVT)  
- **Base de datos:** PostgreSQL
- **Autenticación:** Sistema personalizado basado en AbstractUser  
- **DevOps / Herramientas:** Docker, Git, GitHub  

### Descripción adicional

El sistema implementa el patrón Model-View-Template (MVT), integrando en un único proyecto la lógica de negocio, renderizado de vistas y persistencia de datos.

Se define un modelo de usuario personalizado que extiende `AbstractUser`, permitiendo mayor flexibilidad en la gestión de autenticación.

El flujo principal incluye creación, edición y eliminación de publicaciones con restricción por autor, así como la gestión de comentarios asociados a cada post.

---

## Funcionalidades Principales

- Registro, inicio y cierre de sesión de usuarios.
- Cambio de contraseña.
- Modelo de usuario personalizado basado en `AbstractUser`.
- CRUD completo de publicaciones con restricción por autor.
- Sistema de comentarios asociado a cada post.
- Control de permisos para edición y eliminación.
- Manejo personalizado de errores HTTP 403 y 404.
- Panel administrativo de Django para gestión interna.

---

## Aspectos Técnicos Destacados

- Implementación de arquitectura monolítica con separación clara por aplicaciones (`blog`, `users`).
- Extensión del modelo de usuario mediante herencia de `AbstractUser`.
- Uso del ORM de Django para modelado relacional.
- Aplicación de control de acceso basado en autenticación y permisos.
- Uso de vistas basadas en clases para estructuración del CRUD.
- Manejo estructurado de errores personalizados.
- Organización modular preparada para escalar nuevas funcionalidades.

---

<!--
## Opciones de Despliegue

### Usando Docker
```bash

```

### Usando git clone
```bash

```
-->
