data "archive_file" "archive" {
  type        = "zip"
  source_file = "${path.module}/app.py"
  output_path = "${path.module}/app.zip"
}

resource "aws_lambda_function" "EsgiAlM2ESauthierTp3Exo1" {
  filename      = data.archive_file.archive.output_path
  function_name = "EsgiAlM2ESauthierTp3Exo1"
  role          = aws_iam_role.EsgiAlM2LambdaESauthierTp3Exo1.arn
  handler       = "app.handler"
  code_sha256   = data.archive_file.archive.output_base64sha256

  runtime = "python3.13"

  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = "ESauthier"
  }
}
