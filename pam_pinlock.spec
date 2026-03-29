Name:           pam_pinlock
Version:        1.0.0
Release:        2%{?dist}
Summary:        Secure PIN-based authentication module for Linux

License:        MIT
URL:            https://github.com/saltnpepper97/pam_pinlock
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pam-devel
BuildRequires:  libargon2-devel
Requires:       pam
Requires:       argon2

%description
pam_pinlock brings Windows Hello-style PIN authentication to Linux systems.
It features Argon2id hashing, rate limiting, and account lockout protection.

%prep
%autosetup -n %{name}-%{version}
# Remove pre-built binaries to force a rebuild with proper flags
rm -f pinlockctl pam_pinlock.so

# Patch Makefile to respect Fedora build flags
sed -i 's/^CC =/CC ?=/' Makefile
sed -i 's/^CFLAGS =/CFLAGS ?=/' Makefile
# Handle LDFLAGS separately: original has LDFLAGS = -shared
# We want LDFLAGS to be the environment LDFLAGS, and -shared to be used only for the .so
sed -i 's/^LDFLAGS = -shared/LDFLAGS ?=/' Makefile
sed -i 's/$(CC) $(CFLAGS) $(LDFLAGS) -o $@/$(CC) $(CFLAGS) $(LDFLAGS) -shared -o $@/' Makefile
# Ensure pinlockctl uses LDFLAGS for hardening
sed -i 's/$(CC) $(CFLAGS) -o/$(CC) $(CFLAGS) $(LDFLAGS) -o/' Makefile

%build
# Fedora build flags are automatically applied by %make_build
%make_build BINDIR=%{_bindir} PAM_MODULE_DIR=/%{_lib}/security

%install
# Override paths to match Fedora directory structure
%make_install \
    BINDIR=%{_bindir} \
    PAM_MODULE_DIR=/%{_lib}/security \
    EXAMPLEDIR=%{_datadir}/%{name}/examples

# Install default config file
install -D -m 644 examples/pinlock.conf %{buildroot}%{_sysconfdir}/pinlock.conf

%files
%license LICENSE
%doc README.md
%config(noreplace) %{_sysconfdir}/pinlock.conf
%{_bindir}/pinlockctl
/%{_lib}/security/pam_pinlock.so
%{_datadir}/%{name}/examples/pinlock.conf

%changelog
* Sun Mar 29 2026 Bernhard Friedreich <friesoft@gmail.com> - 1.0.0-2
- Fix missing debug symbols by forcing rebuild and patching Makefile
- Install default config file at /etc/pinlock.conf

* Sun Mar 29 2026 Bernhard Friedreich <friesoft@gmail.com> - 1.0.0-1
- Initial package for Fedora
