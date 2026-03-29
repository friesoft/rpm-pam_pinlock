## Prerequisites
```
$ sudo dnf install mock
$ sudo usermod -a -G mock username
```

## Building
```
$ rpmdev-setuptree 
$ spectool -g -C ~/rpmbuild/SOURCES pam_pinlock.spec
$ rpmbuild -bs pam_pinlock.spec
$ mock --enable-network -r fedora-43-x86_64 rebuild ~/rpmbuild/SRPMS/pam_pinlock-1.0.0-1.fc43.src.rpm 
```

