# Caminhos comuns à compilação local e ao Overleaf.
# O diretório de saída local é definido pelo Makefile.
use Cwd qw(abs_path);
use File::Basename qw(dirname);
use Config;

my $project_dir = dirname(abs_path(__FILE__));
my $separator = $Config{path_sep};

# O campo vazio final preserva os diretórios padrão da instalação TeX.
$ENV{'TEXINPUTS'} = join($separator, "$project_dir/vendor//", $project_dir,
    $ENV{'TEXINPUTS'} // '');
$ENV{'BSTINPUTS'} = join($separator, "$project_dir/vendor/abntex2//",
    $ENV{'BSTINPUTS'} // '');
$ENV{'BIBINPUTS'} = join($separator, $project_dir, "$project_dir/vendor/abntex2//",
    $ENV{'BIBINPUTS'} // '');
