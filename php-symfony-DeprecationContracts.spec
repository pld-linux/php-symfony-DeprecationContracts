%define		php_min_version 8.1
Summary:	Symfony Deprecation Contracts - trigger deprecation notices
Name:		php-symfony-DeprecationContracts
Version:	3.6.0
Release:	1
License:	MIT
Group:		Development/Languages/PHP
Source0:	https://github.com/symfony/deprecation-contracts/archive/v%{version}/deprecation-contracts-%{version}.tar.gz
# Source0-md5:	bdd1e9e3a4cae2d7eb2f483bcd090afc
URL:		https://github.com/symfony/deprecation-contracts
BuildRequires:	rpmbuild(macros) >= 1.610
Requires:	php(core) >= %{php_min_version}
Requires:	php-dirs >= 1.6
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A generic function and convention to trigger deprecation notices. This
package provides the trigger_deprecation() function used by Symfony
components and other PHP libraries.

%prep
%setup -q -n deprecation-contracts-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Contracts/Deprecation
cp -a function.php $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Contracts/Deprecation

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%dir %{php_data_dir}/Symfony
%dir %{php_data_dir}/Symfony/Contracts
%dir %{php_data_dir}/Symfony/Contracts/Deprecation
%{php_data_dir}/Symfony/Contracts/Deprecation/function.php
