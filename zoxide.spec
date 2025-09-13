%global debug_package %{nil}

Name:		zoxide
Version:	0.9.8
Release:	1
Source0:	https://github.com/ajeetdsouza/zoxide/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:	%{name}-%{version}-vendor.tar.gz
Summary:	A smarter cd command. Supports all major shells.
URL:		https://github.com/ajeetdsouza/zoxide
License:	MIT
Group:		Terminal/Utility
BuildRequires:	cargo

%description
zoxide is a smarter cd command, inspired by z and autojump.

It remembers which directories you use most frequently, so you can "jump" to them in just a few keystrokes.
zoxide works on all major shells.

%prep
%autosetup -p1
tar zxf %{S:1}
mkdir -p .cargo
cat >> .cargo/config.toml << EOF

[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"

EOF

%build
cargo build --release --frozen

%install
install -Dpm775 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm 644 man/man1/zoxide*.1 -t %{buildroot}%{_mandir}/man1/
install -Dpm 644 contrib/completions/zoxide.bash -t %{buildroot}%{_datadir}/bash-completions/completions/
install -Dpm 644 contrib/completions/zoxide.fish -t %{buildroot}%{_datadir}/fish-completions/completions/
install -Dpm 644 contrib/completions/_zoxide  -t %{buildroot}%{_datadir}/zsh-completions/completions/

%files
%license LICENSE
%{_bindir}/%{name}
%{_datadir}/bash-completions/completions/zoxide.bash
%{_datadir}/fish-completions/completions/zoxide.fish
%{_datadir}/zsh-completions/completions/_zoxide
%{_mandir}/man1/zoxide*
