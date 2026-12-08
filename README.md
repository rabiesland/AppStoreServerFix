# AppStoreServerFix - bag.xml rewriter for legacy macOS

This *should* fix the invalid certificate issues that bags from apple have. This does not fix any other functionality

The web server is based on [JankyWebServer](https://github.com/rabiesland/JankyWebServer), my HTTP implementation I made on top of a threading sockets server.

### Using

Run server.py using Python 3.14. The only dependency it has is `requests` which you can get from pip.

Redirect all requests to `phobos.apple.com` and `ax.init.itunes.apple.com` to the address this server is hosted at.